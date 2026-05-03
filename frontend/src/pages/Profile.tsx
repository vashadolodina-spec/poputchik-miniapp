import { Link } from "react-router-dom";
import Header from "../components/Layout/Header";
import { redeemCoins } from "../services/api";
import { useUserStore } from "../store/userStore";

export default function Profile() {
  const profile = useUserStore((s) => s.profile);
  const bootstrap = useUserStore((s) => s.bootstrap);

  return (
    <>
      <Header title="Профиль" />
      <div className="card">
        <div>{profile?.first_name}</div>
        <div>@{profile?.username}</div>
        <div>Монеты: {profile?.coins ?? 0}</div>
        <div>
          Подписка: {profile?.premium_type ?? "free"} до {profile?.premium_expires_at ?? "-"}
        </div>
      </div>
      <button
        className="btn"
        onClick={async () => {
          await redeemCoins();
          await bootstrap();
        }}
      >
        Магазин: обменять 500 монет
      </button>
      <Link className="btn" to="/my-routes">
        Мои маршруты
      </Link>
      <Link className="btn" to="/my-russia">
        Моя Россия
      </Link>
      <Link className="btn" to="/family-tracking">
        Семейный трекинг
      </Link>
      <a className="btn" href="https://t.me" target="_blank">
        Помощь
      </a>
    </>
  );
}
