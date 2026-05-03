import Header from "../components/Layout/Header";
import RouteMap from "../components/RoutePlanner/RouteMap";
import Timeline from "../components/RoutePlanner/Timeline";
import HotelCard from "../components/RoutePlanner/HotelCard";
import { arrived, continueRoute, updateLocation } from "../services/api";
import { useRouteStore } from "../store/routeStore";
import { useGeolocation } from "../hooks/useGeolocation";

const actionButtons = ["Я на месте", "Едем дальше", "Заправка", "Поесть", "Фото", "Парковка", "Отель", "Поделиться"];

export default function ActiveRoute() {
  const active = useRouteStore((s) => s.active);
  const coords = useGeolocation();

  const onAction = async (label: string) => {
    if (!active?.id) return;
    if (label === "Я на месте") {
      await arrived(active.id, "Текущая точка", "Город");
    }
    if (label === "Едем дальше") {
      await continueRoute(active.id);
    }
  };

  const sendLocation = async () => {
    if (!active?.id || !coords) return;
    await updateLocation(active.id, coords.lat, coords.lon);
  };

  return (
    <>
      <Header title="Активный маршрут" />
      <RouteMap />
      <Timeline timeline={active?.timeline ?? []} />
      <HotelCard name="Эконом отель" price={2500} rating={4.2} />
      <HotelCard name="Комфорт отель" price={5200} rating={4.6} />
      <HotelCard name="Бизнес отель" price={8900} rating={4.8} />
      <div className="card">
        {actionButtons.map((label) => (
          <button key={label} className="chip" onClick={() => onAction(label)}>
            {label}
          </button>
        ))}
      </div>
      <button className="btn btn-primary" onClick={sendLocation}>
        Обновить геопозицию
      </button>
    </>
  );
}
