type Props = { lat?: number; lon?: number; zoom?: number };

export default function RouteMap({ lat = 55.751244, lon = 37.618423, zoom = 9 }: Props) {
  const src = `https://yandex.ru/map-widget/v1/?ll=${lon}%2C${lat}&z=${zoom}`;
  return (
    <div className="card" style={{ padding: 0, overflow: "hidden" }}>
      <iframe title="yandex-map" src={src} width="100%" height="260" frameBorder={0} />
    </div>
  );
}
