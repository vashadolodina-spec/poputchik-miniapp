type Props = {
  value: string;
  setValue: (v: string) => void;
  onSend: () => void;
};

export default function ChatInterface({ value, setValue, onSend }: Props) {
  return (
    <div className="card">
      <input
        value={value}
        onChange={(e) => setValue(e.target.value)}
        placeholder="Куда едем?"
        style={{ width: "100%", padding: 10, borderRadius: 8 }}
      />
      <button className="btn btn-primary" onClick={onSend}>
        Построить
      </button>
    </div>
  );
}
