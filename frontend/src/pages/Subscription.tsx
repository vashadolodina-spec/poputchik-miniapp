import Header from "../components/Layout/Header";
import PlansModal from "../components/Subscription/PlansModal";
import PaymentButton from "../components/Subscription/PaymentButton";
import { createInvoice } from "../services/api";
import { getWebApp } from "../services/telegram";

export default function Subscription() {
  const pay = async (plan: "individual" | "family") => {
    const invoice = await createInvoice(plan);
    const app = getWebApp();
    if (app?.openInvoice) {
      app.openInvoice(invoice.invoice_url);
    } else {
      window.open(invoice.invoice_url, "_blank");
    }
  };

  return (
    <>
      <Header title="Подписка" />
      <div className="card">Free / Individual / Family</div>
      <PlansModal onPick={pay} />
      <PaymentButton label="Оплатить Individual 349⭐" onClick={() => pay("individual")} />
      <PaymentButton label="Оплатить Family 649⭐" onClick={() => pay("family")} />
    </>
  );
}
