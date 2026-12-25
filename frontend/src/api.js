const API_BASE_URL = "http://127.0.0.1:8000";

export async function checkBackend() {
  const response = await fetch(`${API_BASE_URL}/health`);

  if (!response.ok) {
    throw new Error("Backend connection failed");
  }

  return response.json();
}

export async function startResearch(topic) {
  const response = await fetch(`${API_BASE_URL}/api/research`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify({ topic }),
  });

  if (!response.ok) {
    throw new Error("Research request failed");
  }

  return response.json();
}

export async function submitReview(threadId, approved, feedback = "") {
  const response = await fetch(
    `${API_BASE_URL}/api/research/${threadId}/review`,
    {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({ approved, feedback }),
    }
  );

  if (!response.ok) {
    throw new Error("Review submission failed");
  }

  return response.json();
}
