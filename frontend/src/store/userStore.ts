import { create } from "zustand";
import { authTelegram, getMe, setAuthToken } from "../services/api";
import { getWebApp, initTelegramApp } from "../services/telegram";

type UserState = {
  token: string;
  profile: any | null;
  bootstrap: () => Promise<void>;
};

export const useUserStore = create<UserState>((set) => ({
  token: "",
  profile: null,
  bootstrap: async () => {
    initTelegramApp();
    const initData = getWebApp()?.initData ?? "";
    const auth = await authTelegram(initData);
    setAuthToken(auth.access_token);
    const me = await getMe();
    set({ token: auth.access_token, profile: me });
  }
}));
