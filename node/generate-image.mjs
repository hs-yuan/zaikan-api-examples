const API = process.env.ZAIKAN_API_URL ?? "https://api.zaikan.design/v1";
const KEY = process.env.ZAIKAN_API_KEY ?? "";

if (!KEY) {
  console.error("Set ZAIKAN_API_KEY first (recommend im_test_... from https://zaikan.design/agent).");
  process.exit(1);
}

const headers = {
  Authorization: `Bearer ${KEY}`,
  "Content-Type": "application/json",
};

const sleep = (ms) => new Promise((resolve) => setTimeout(resolve, ms));

const createRes = await fetch(`${API}/tasks/create`, {
  method: "POST",
  headers,
  body: JSON.stringify({
    modelId: "image/i07",
    params: {
      prompt: "Minimalist ceramic coffee mug on a pale oak table, soft window light, clean composition",
      aspectRatio: "1:1",
      quality: "2k",
    },
  }),
});

if (!createRes.ok) {
  throw new Error(`Create failed (${createRes.status}): ${await createRes.text()}`);
}

const { data: created } = await createRes.json();
const taskId = created.task.id;
console.log(`Created task: ${taskId}`);

while (true) {
  const pollRes = await fetch(`${API}/tasks/${taskId}`, { headers });
  if (!pollRes.ok) {
    throw new Error(`Poll failed (${pollRes.status}): ${await pollRes.text()}`);
  }
  const { data } = await pollRes.json();
  const status = data.task.status;
  console.log(`Status: ${status}`);
  if (["succeeded", "failed", "refunded"].includes(status)) {
    console.log("Result:", JSON.stringify(data.asset, null, 2));
    break;
  }
  await sleep(2000);
}
