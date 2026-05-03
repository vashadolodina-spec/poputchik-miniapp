import { useState } from "react";
import { useNavigate } from "react-router-dom";
import ChatInterface from "../components/RoutePlanner/ChatInterface";
import Header from "../components/Layout/Header";
import { activateRoute, generateRoutes } from "../services/api";
import { useRouteStore } from "../store/routeStore";

export default function Planner() {
  const [text, setText] = useState("");
  const [variants, setVariants] = useState<any>(null);
  const setGenerated = useRouteStore((s) => s.setGenerated);
  const setActive = useRouteStore((s) => s.setActive);
  const navigate = useNavigate();

  const onSend = async () => {
    const [fromCity, toCity] = text.split("->").map((x) => x.trim());
    const data = await generateRoutes({ from_city: fromCity, to_city: toCity, prompt: text });
    setVariants(data);
    setGenerated(data);
  };

  const selectVariant = async (variant: "fast" | "rich" | "gastro") => {
    const payload = variants[variant];
    const route = await activateRoute(Date.now() % 1000000, variant, payload.stops, []);
    setActive(route);
    navigate("/active-route");
  };

  return (
    <>
      <Header title="Планировщик" />
      <div className="chips">
        {["Москва -> Суздаль", "СПб -> Псков", "Казань -> Йошкар-Ола"].map((s) => (
          <button key={s} className="chip" onClick={() => setText(s)}>
            {s}
          </button>
        ))}
      </div>
      <ChatInterface value={text} setValue={setText} onSend={onSend} />
      {variants &&
        (["fast", "rich", "gastro"] as const).map((variant) => (
          <button key={variant} className="btn btn-primary" onClick={() => selectVariant(variant)}>
            {variant} ({variants[variant].total_time_hours}ч)
          </button>
        ))}
    </>
  );
}
