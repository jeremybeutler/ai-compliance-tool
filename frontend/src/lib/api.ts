const API_URL = import.meta.env.VITE_API_URL ?? "http://127.0.0.1:8000";

export interface CreateReviewPayload {
  requirement_id: string;
  status: "PASS" | "FAIL";
  rationale?: string;
}

export interface ReviewResponse {
  id: string;
  requirement_id: string;
  status: "PASS" | "FAIL";
  rationale?: string;
  reviewed_at: string;
}

export async function getRequirements() {
  const res = await fetch(`${API_URL}/requirements/`);
  if (!res.ok) throw new Error("Failed to fetch requirements");
  return res.json();
}

export async function getReviews() {
  const res = await fetch(`${API_URL}/reviews/`);
  if (!res.ok) throw new Error("Failed to fetch reviews");
  return res.json();
}

export async function createReview(payload: CreateReviewPayload): Promise<ReviewResponse> {
  try {
    const { requirement_id, status, rationale } = payload;
    const res = await fetch(`${API_URL}/reviews/`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        requirement_id: requirement_id,
        status: status,
        rationale: rationale
      })
    });
    if (!res.ok) throw new Error("Failed to create review");
    const data = await res.json();
    console.log("Review created:", data);
  
    return data;
  }
  catch (err) {
    console.error("Error creating review:", err);
    throw err;
  }
}