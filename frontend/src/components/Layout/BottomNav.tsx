import { Link } from "react-router-dom";

const tabs = [
  ["/", "Home"],
  ["/planner", "Planner"],
  ["/active-route", "Route"],
  ["/my-routes", "My Routes"],
  ["/profile", "Profile"]
];

export default function BottomNav() {
  return (
    <nav className="card" style={{ position: "sticky", bottom: 8, display: "flex", gap: 8, overflowX: "auto" }}>
      {tabs.map(([to, label]) => (
        <Link key={to} to={to} className="chip">
          {label}
        </Link>
      ))}
    </nav>
  );
}
