type Props = { name: string; price?: number; rating?: number };

export default function HotelCard({ name, price, rating }: Props) {
  return (
    <div className="card">
      <b>{name}</b>
      <div>Цена: {price ?? "-"} RUB</div>
      <div>Рейтинг: {rating ?? "-"}</div>
      <button className="btn">Забронировать</button>
    </div>
  );
}
