import express from "express";
import axios from "axios";

const app = express();
app.use(express.json());

const BOT_TOKEN = process.env.TELEGRAM_BOT_TOKEN;
const FRONTEND_URL = process.env.FRONTEND_URL;
const BOT_WEBHOOK_URL = process.env.BOT_WEBHOOK_URL;
const tg = axios.create({ baseURL: `https://api.telegram.org/bot${BOT_TOKEN}` });

app.post("/webhook", async (req, res) => {
  const message = req.body?.message;
  if (message?.text === "/start") {
    await tg.post("/sendMessage", {
      chat_id: message.chat.id,
      text: "Открой Попутчик в Telegram Mini App",
      reply_markup: {
        inline_keyboard: [[{ text: "Открыть Попутчик", web_app: { url: FRONTEND_URL } }]]
      }
    });
  }
  res.sendStatus(200);
});

app.get("/health", (_, res) => res.json({ status: "ok" }));

const port = Number(process.env.PORT || 3000);
app.listen(port, async () => {
  if (BOT_WEBHOOK_URL) {
    try {
      await tg.post("/setWebhook", { url: BOT_WEBHOOK_URL });
    } catch (err) {
      console.error("setWebhook failed", err?.response?.data || err.message);
    }
  }
  console.log(`telegram-bot listening on ${port}`);
});
