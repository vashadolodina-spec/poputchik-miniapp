type Props = { onClick: () => void; label: string };

export default function PaymentButton({ onClick, label }: Props) {
  return (
    <button className="btn btn-primary" onClick={onClick}>
      {label}
    </button>
  );
}
