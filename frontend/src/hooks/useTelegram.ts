import { useMemo } from "react";
import { getWebApp } from "../services/telegram";

export const useTelegram = () => {
  const app = useMemo(() => getWebApp(), []);
  return {
    app,
    user: app?.initDataUnsafe?.user ?? null
  };
};
