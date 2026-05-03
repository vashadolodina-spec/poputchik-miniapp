type Props = { user_id: number; last_update: string };

export default function MemberCard({ user_id, last_update }: Props) {
  return (
    <div className="card">
      <b>Участник {user_id}</b>
      <div>Последняя активность: {last_update}</div>
    </div>
  );
}
