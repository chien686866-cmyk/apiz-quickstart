const { APIZ_API_KEY: key, APIZ_MODEL } = process.env
if (!key) throw new Error("Thiếu APIZ_API_KEY")

const response = await fetch("https://api.apiz.vn/v1/chat/completions", {
  method: "POST",
  redirect: "error",
  signal: AbortSignal.timeout(60000),
  headers: {
    Authorization: "Bearer " + key,
    "Content-Type": "application/json",
  },
  body: JSON.stringify({
    model: APIZ_MODEL || "gpt-6-luna",
    messages: [{ role: "user", content: "Giải thích HTTP 429 trong một câu." }],
  }),
})
if (!response.ok) throw new Error("HTTP " + response.status + " — xem README")
const data = await response.json()
console.log(data.choices[0].message.content)
console.log("Token:", data.usage ?? {})
