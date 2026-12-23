export type Role =
  | 'client_requester'
  | 'client_approver'
  | 'consultant_valuer'
  | 'consultant_manager'

export type TicketStatus =
  | 'new'
  | 'in_valuation'
  | 'waiting_clarification'
  | 'internal_review'
  | 'pending_client_approval'
  | 'approved'
  | 'rejected'

export interface DemoIdentity {
  username: string
  display_name: string
  roles: Role[]
  services: string[]
}

export interface Service {
  id: number
  name: string
}

export interface TicketMessage {
  id: number
  author: string
  body: string
  created_at: string
}

export interface TicketHistory {
  previous_status: string
  new_status: TicketStatus
  changed_by: string | null
  created_at: string
}

export interface Ticket {
  id: number
  service: string
  service_id: number
  created_by: string
  assigned_valuer: string | null
  title: string
  description: string
  expected_result: string
  client_classification: 'incident' | 'request' | 'unsure'
  consultant_classification: 'incident' | 'request' | null
  scope: string
  estimated_hours: string | null
  status: TicketStatus
  decision_reason: string
  shared_comments: TicketMessage[]
  history: TicketHistory[]
  created_at: string
  updated_at: string
}

export class ApiError extends Error {
  readonly status: number

  constructor(message: string, status: number) {
    super(message)
    this.name = 'ApiError'
    this.status = status
  }
}

function messageFromPayload(payload: unknown): string {
  if (typeof payload === 'string') return payload
  if (payload && typeof payload === 'object') {
    const values = Object.values(payload)
    const messages = values.flatMap((value) =>
      Array.isArray(value) ? value.filter((item): item is string => typeof item === 'string') : [],
    )
    if (messages.length) return messages.join(' ')
    const detail = Reflect.get(payload, 'detail')
    if (typeof detail === 'string') return detail
  }
  return 'La solicitud no pudo completarse.'
}

async function request<T>(
  path: string,
  username?: string,
  init: RequestInit = {},
): Promise<T> {
  const headers = new Headers(init.headers)
  headers.set('Accept', 'application/json')
  if (init.body) headers.set('Content-Type', 'application/json')
  if (username) headers.set('X-Demo-User', username)

  const response = await fetch(`/api/v1${path}`, { ...init, headers })
  const payload: unknown = await response.json()
  if (!response.ok) throw new ApiError(messageFromPayload(payload), response.status)
  return payload as T
}

function post<T>(path: string, username: string, body: unknown): Promise<T> {
  return request<T>(path, username, {
    method: 'POST',
    body: JSON.stringify(body),
  })
}

export const api = {
  identities: () => request<DemoIdentity[]>('/demo-identities/'),
  services: (username: string) => request<Service[]>('/services/', username),
  tickets: (username: string) => request<Ticket[]>('/tickets/', username),
  internalNotes: (username: string, ticketId: number) =>
    request<TicketMessage[]>(`/tickets/${ticketId}/internal-notes/`, username),
  createTicket: (
    username: string,
    body: {
      service_id: number
      title: string
      description: string
      expected_result: string
      client_classification: Ticket['client_classification']
    },
  ) => post<Ticket>('/tickets/', username, body),
  addComment: (username: string, ticketId: number, body: string) =>
    post<TicketMessage>(`/tickets/${ticketId}/comments/`, username, { body }),
  addInternalNote: (username: string, ticketId: number, body: string) =>
    post<TicketMessage>(`/tickets/${ticketId}/internal-notes/`, username, { body }),
  requestClarification: (username: string, ticketId: number, body: string) =>
    post<Ticket>(`/tickets/${ticketId}/request-clarification/`, username, { body }),
  assignValuer: (username: string, ticketId: number, valuer_username: string) =>
    post<Ticket>(`/tickets/${ticketId}/assignment/`, username, { valuer_username }),
  submitValuation: (
    username: string,
    ticketId: number,
    body: {
      consultant_classification: 'incident' | 'request'
      scope: string
      estimated_hours: number
    },
  ) => post<Ticket>(`/tickets/${ticketId}/valuation/`, username, body),
  presentTicket: (username: string, ticketId: number) =>
    post<Ticket>(`/tickets/${ticketId}/present/`, username, {}),
  decideTicket: (
    username: string,
    ticketId: number,
    body: { approved: boolean; reason?: string },
  ) => post<Ticket>(`/tickets/${ticketId}/decision/`, username, body),
}
