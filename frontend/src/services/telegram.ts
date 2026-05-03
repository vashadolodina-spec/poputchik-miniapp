export type TelegramUser = {
  id: number;
  first_name?: string;
  username?: string;
  photo_url?: string;
};

type TelegramWebApp = {
  ready: () => void;
  expand: () => void;
  initData: string;
  initDataUnsafe: { user?: TelegramUser };
  openInvoice?: (url: string, cb?: (status: string) => void) => void;
};

declare global {
  interface Window {
    Telegram?: { WebApp?: TelegramWebApp };
  }
}

export function getWebApp(): TelegramWebApp | null {
  return window.Telegram?.WebApp ?? null;
}

export function initTelegramApp(): TelegramUser | null {
  const app = getWebApp();
  if (!app) {
    return null;
  }
  app.ready();
  app.expand();
  return app.initDataUnsafe.user ?? null;
}
