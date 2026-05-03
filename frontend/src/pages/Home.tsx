import { Link } from "react-router-dom";
import Header from "../components/Layout/Header";
import { useUserStore } from "../store/userStore";

export default function Home() {
  const profile = useUserStore((s) => s.profile);

  return (
    <>
      <Header title="Главная" />
      <div className="card">Привет, {profile?.first_name ?? "путешественник"}!</div>
      <div className="card">
        <div>Подписка: {profile?.premium_type ?? "free"}</div>
        <div>Пробных маршрутов осталось: {profile?.remaining_trial_routes ?? "-"}</div>
        <div>Монеты: {profile?.coins ?? 0}</div>
      </div>
      <Link className="btn btn-primary" to="/planner">
        Построить новый маршрут
      </Link>
      <Link className="btn" to="/my-russia">
        Моя Россия
      </Link>
    </>
  );
}
