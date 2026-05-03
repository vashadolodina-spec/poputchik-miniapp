type Props = { title: string; description?: string };

export default function LocationCard({ title, description }: Props) {
  return (
    <div className="card">
      <b>{title}</b>
      <div>{description}</div>
    </div>
  );
}
