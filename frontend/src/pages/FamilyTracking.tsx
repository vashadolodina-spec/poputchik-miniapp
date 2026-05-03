import { useEffect, useMemo, useState } from "react";
import Header from "../components/Layout/Header";
import FamilyMap from "../components/Tracking/FamilyMap";
import MemberCard from "../components/Tracking/MemberCard";
import { createFamily, createInvite, getFamilyTracking, joinFamily } from "../services/api";

export default function FamilyTracking() {
  const [members, setMembers] = useState<any[]>([]);
  const ws = useMemo(() => {
    const base = (import.meta.env.VITE_WS_URL ?? "ws://localhost:8000").replace(/\/$/, "");
    return new WebSocket(`${base}/ws/tracking/1?user_id=0`);
  }, []);

  useEffect(() => {
    getFamilyTracking()
      .then((d) => setMembers(d.members ?? []))
      .catch(() => undefined);
    ws.onmessage = (ev) => {
      const payload = JSON.parse(ev.data);
      if (payload.type === "alert") {
        alert(payload.message);
        return;
      }
      setMembers((prev) => [...prev.filter((m) => m.user_id !== payload.user_id), payload]);
    };
    return () => ws.close();
  }, [ws]);

  return (
    <>
      <Header title="Семейный трекинг" />
      <button className="btn" onClick={() => createFamily()}>
        Создать семейную группу
      </button>
      <button className="btn" onClick={async () => alert((await createInvite()).invite_code)}>
        Пригласить участника
      </button>
      <button className="btn" onClick={() => joinFamily(prompt("Invite code") ?? "")}>
        Присоединиться
      </button>
      <FamilyMap points={members} />
      {members.map((m) => (
        <MemberCard key={m.user_id} user_id={m.user_id} last_update={m.last_update} />
      ))}
    </>
  );
}
