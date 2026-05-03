import Header from "../components/Layout/Header";
import RouteMap from "../components/RoutePlanner/RouteMap";

export default function MyRussia() {
  return (
    <>
      <Header title="Моя Россия" />
      <RouteMap lat={57.6261} lon={39.8845} zoom={4} />
      <div className="card">
        <div>Городов посещено: 0</div>
        <div>Мест посещено: 0</div>
        <div>Следующий уровень: 0%</div>
      </div>
    </>
  );
}
