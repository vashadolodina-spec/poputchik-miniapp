import { useEffect, useState } from "react";
import Header from "../components/Layout/Header";
import { getMyRoutes } from "../services/api";

export default function MyRoutes() {
  const [routes, setRoutes] = useState<any[]>([]);

  useEffect(() => {
    getMyRoutes().then(setRoutes).catch(() => setRoutes([]));
  }, []);

  return (
    <>
      <Header title="Мои маршруты" />
      {routes.map((r) => (
        <div className="card" key={r.id}>
          <b>
            {r.from_city}
            {" -> "}
            {r.to_city}
          </b>
          <div>{r.variant}</div>
          <div>{new Date(r.created_at).toLocaleString()}</div>
        </div>
      ))}
    </>
  );
}
