type Props = { timeline: Array<any> };

export default function Timeline({ timeline }: Props) {
  return (
    <div className="card">
      {timeline.map((item, idx) => (
        <div key={idx}>
          {item.time ?? "-"} - {item.name ?? item.city ?? "Точка"}
        </div>
      ))}
    </div>
  );
}
