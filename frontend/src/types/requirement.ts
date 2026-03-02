export interface Framework {
  id: string
  name: string
  version: string
  description?: string
}

export interface Requirement {
  id: string
  framework: Framework
  control_id: string
  title: string
  description: string
}
