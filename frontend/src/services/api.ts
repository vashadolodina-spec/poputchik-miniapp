import axios from "axios";

const api = axios.create({
  baseURL: import.meta.env.VITE_API_URL ?? "http://localhost:8000"
});

export type RouteVariant = {
  total_time_hours: number;
  stops: Array<{ time: string; name: string; duration_min: number; price: number; description: string }>;
};

export const setAuthToken = (token?: string) => {
  if (!token) {
    delete api.defaults.headers.common.Authorization;
    return;
  }
  api.defaults.headers.common.Authorization = `Bearer ${token}`;
};

export const authTelegram = async (initData: string) =>
  (await api.post("/api/auth/telegram", { init_data: initData })).data;

export const getMe = async () => (await api.get("/api/user/me")).data;
export const getCoins = async () => (await api.get("/api/user/coins")).data;
export const redeemCoins = async () => (await api.post("/api/user/redeem-coins", { months: 1 })).data;

export const generateRoutes = async (payload: { from_city: string; to_city: string; prompt: string }) =>
  (await api.post("/api/routes/generate", payload)).data as {
    fast: RouteVariant;
    rich: RouteVariant;
    gastro: RouteVariant;
  };

export const activateRoute = async (routeId: number, variant: string, timeline: unknown[], hotels: unknown[]) =>
  (await api.post(`/api/routes/${routeId}/activate`, { variant, timeline, hotels })).data;

export const getMyRoutes = async () => (await api.get("/api/routes/my")).data;
export const getActiveRoute = async (userId: number) => (await api.get(`/api/routes/active/${userId}`)).data;
export const updateLocation = async (routeId: number, lat: number, lon: number) =>
  (await api.post(`/api/routes/${routeId}/location`, { lat, lon })).data;
export const arrived = async (routeId: number, place_name: string, city: string) =>
  (await api.post(`/api/routes/${routeId}/arrived`, { place_name, city })).data;
export const continueRoute = async (routeId: number) => (await api.post(`/api/routes/${routeId}/continue`)).data;
export const nearby = async (lat: number, lon: number, category: "fuel" | "cafe" | "parking") =>
  (await api.get("/api/places/nearby", { params: { lat, lon, category } })).data;

export const createInvoice = async (plan: "individual" | "family") =>
  (await api.post("/api/subscription/create-invoice", { plan })).data;

export const createFamily = async () => (await api.post("/api/family/create", { member_telegram_ids: [] })).data;
export const createInvite = async () => (await api.post("/api/family/invite")).data;
export const joinFamily = async (invite_code: string) => (await api.post("/api/family/join", { invite_code })).data;
export const getFamilyTracking = async () => (await api.get("/api/family/tracking")).data;

export default api;
