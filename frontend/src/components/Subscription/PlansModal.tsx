type Props = { onPick: (plan: "individual" | "family") => void };

export default function PlansModal({ onPick }: Props) {
  return (
    <div className="card">
      <h4>Тарифы</h4>
      <button className="btn" onClick={() => onPick("individual")}>
        Individual 349⭐
      </button>
      <button className="btn" onClick={() => onPick("family")}>
        Family 649⭐
      </button>
    </div>
  );
}
