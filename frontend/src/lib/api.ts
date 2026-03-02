import type { Requirement } from '../types/requirement'
import type { Review, ReviewStatus } from '../types/review'

export interface CreateReviewPayload {
  requirement_id: string
  status: ReviewStatus
  rationale?: string
}

const API_BASE_URL = 'http://127.0.0.1:8000'

export async function getRequirements(): Promise<Requirement[]> {
  const response = await fetch(`${API_BASE_URL}/requirements/`)
  if (!response.ok) {
    throw new Error('Failed to fetch requirements')
  }

  return response.json() as Promise<Requirement[]>
}

export async function getReviews(): Promise<Review[]> {
  const response = await fetch(`${API_BASE_URL}/reviews/`)
  if (!response.ok) {
    throw new Error('Failed to fetch reviews')
  }

  return response.json() as Promise<Review[]>
}

export async function createReview(payload: CreateReviewPayload): Promise<Review> {
  const response = await fetch(`${API_BASE_URL}/reviews/`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(payload),
  })

  if (!response.ok) {
    throw new Error('Failed to create review')
  }

  return response.json() as Promise<Review>
}
