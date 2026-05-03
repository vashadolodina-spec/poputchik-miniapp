type Props = { points: Array<{ user_id: number; lat: number; lon: number }> };

export default function FamilyMap({ points }: Props) {
  return (
    <div className="card">
      <b>Карта семьи</b>
      {points.map((p) => (
        <div key={p.user_id}>
          {p.user_id}: {p.lat.toFixed(4)}, {p.lon.toFixed(4)}
        </div>
      ))}
    </div>
  );
}
