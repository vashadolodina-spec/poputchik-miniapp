import { useEffect } from "react";
import { Route, Routes } from "react-router-dom";
import BottomNav from "./components/Layout/BottomNav";
import Home from "./pages/Home";
import Planner from "./pages/Planner";
import ActiveRoute from "./pages/ActiveRoute";
import MyRoutes from "./pages/MyRoutes";
import MyRussia from "./pages/MyRussia";
import FamilyTracking from "./pages/FamilyTracking";
import Subscription from "./pages/Subscription";
import Profile from "./pages/Profile";
import { useUserStore } from "./store/userStore";

export default function App() {
  const bootstrap = useUserStore((s) => s.bootstrap);

  useEffect(() => {
    bootstrap().catch(() => undefined);
  }, [bootstrap]);

  return (
    <div className="page">
      <Routes>
        <Route path="/" element={<Home />} />
        <Route path="/planner" element={<Planner />} />
        <Route path="/active-route" element={<ActiveRoute />} />
        <Route path="/my-routes" element={<MyRoutes />} />
        <Route path="/my-russia" element={<MyRussia />} />
        <Route path="/family-tracking" element={<FamilyTracking />} />
        <Route path="/subscription" element={<Subscription />} />
        <Route path="/profile" element={<Profile />} />
      </Routes>
      <BottomNav />
    </div>
  );
}
