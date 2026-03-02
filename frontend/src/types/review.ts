export type ReviewStatus = 'PASS' | 'FAIL'

export interface Review {
  id: string
  requirement_id: string
  status: ReviewStatus
  rationale?: string
  reviewed_at?: string
}
