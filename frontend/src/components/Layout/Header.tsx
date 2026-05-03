type Props = { title: string };

export default function Header({ title }: Props) {
  return (
    <header className="card">
      <h3 style={{ margin: 0 }}>{title}</h3>
    </header>
  );
}
