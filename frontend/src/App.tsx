import { useEffect, useMemo, useState, type FormEvent } from 'react'
import { api, type DemoIdentity, type Service, type Ticket, type TicketMessage } from './api'
import './App.css'

const statusLabels: Record<Ticket['status'], string> = {
  new: 'Nuevo',
  in_valuation: 'En valoracion',
  waiting_clarification: 'Esperando aclaracion',
  internal_review: 'Revision interna',
  pending_client_approval: 'Pendiente del cliente',
  approved: 'Aprobado',
  rejected: 'Rechazado',
}

const classificationLabels: Record<Ticket['client_classification'], string> = {
  incident: 'Incidencia',
  request: 'Peticion',
  unsure: 'No estoy seguro',
}

function errorMessage(error: unknown): string {
  return error instanceof Error ? error.message : 'Error inesperado al comunicarse con el servicio.'
}

function App() {
  const [identities, setIdentities] = useState<DemoIdentity[]>([])
  const [identity, setIdentity] = useState<DemoIdentity | null>(null)
  const [services, setServices] = useState<Service[]>([])
  const [tickets, setTickets] = useState<Ticket[]>([])
  const [selectedId, setSelectedId] = useState<number | null>(null)
  const [internalNotes, setInternalNotes] = useState<TicketMessage[]>([])
  const [error, setError] = useState('')
  const [loading, setLoading] = useState(false)
  const [saving, setSaving] = useState(false)
  const [serviceId, setServiceId] = useState('')
  const [title, setTitle] = useState('')
  const [description, setDescription] = useState('')
  const [expectedResult, setExpectedResult] = useState('')
  const [clientClassification, setClientClassification] =
    useState<Ticket['client_classification']>('unsure')
  const [comment, setComment] = useState('')
  const [internalNote, setInternalNote] = useState('')
  const [valuerUsername, setValuerUsername] = useState('consultant-valuer')
  const [consultantClassification, setConsultantClassification] =
    useState<'incident' | 'request'>('request')
  const [scope, setScope] = useState('')
  const [estimatedHours, setEstimatedHours] = useState('')
  const [rejectionReason, setRejectionReason] = useState('')

  const selectedTicket = useMemo(
    () => tickets.find((ticket) => ticket.id === selectedId) ?? null,
    [selectedId, tickets],
  )
  const isRequester = identity?.roles.includes('client_requester') ?? false
  const isApprover = identity?.roles.includes('client_approver') ?? false
  const isManager = identity?.roles.includes('consultant_manager') ?? false
  const isConsultant =
    identity?.roles.some((role) => role === 'consultant_manager' || role === 'consultant_valuer') ??
    false

  useEffect(() => {
    let active = true
    api.identities()
      .then((items) => {
        if (!active) return
        setIdentities(items)
        setIdentity(items[0] ?? null)
      })
      .catch((loadError: unknown) => {
        if (active) setError(errorMessage(loadError))
      })
    return () => {
      active = false
    }
  }, [])

  useEffect(() => {
    if (!identity) {
      setServices([])
      setTickets([])
      setSelectedId(null)
      return
    }

    let active = true
    setLoading(true)
    setError('')
    Promise.all([api.services(identity.username), api.tickets(identity.username)])
      .then(([nextServices, nextTickets]) => {
        if (!active) return
        setServices(nextServices)
        setTickets(nextTickets)
        setServiceId((current) =>
          nextServices.some((service) => String(service.id) === current)
            ? current
            : String(nextServices[0]?.id ?? ''),
        )
        setSelectedId((current) =>
          nextTickets.some((ticket) => ticket.id === current)
            ? current
            : (nextTickets[0]?.id ?? null),
        )
      })
      .catch((loadError: unknown) => {
        if (active) setError(errorMessage(loadError))
      })
      .finally(() => {
        if (active) setLoading(false)
      })
    return () => {
      active = false
    }
  }, [identity])

  useEffect(() => {
    if (!identity || !selectedTicket || !isConsultant) {
      setInternalNotes([])
      return
    }
    let active = true
    api.internalNotes(identity.username, selectedTicket.id)
      .then((notes) => {
        if (active) setInternalNotes(notes)
      })
      .catch((loadError: unknown) => {
        if (active) setError(errorMessage(loadError))
      })
    return () => {
      active = false
    }
  }, [identity, isConsultant, selectedTicket])

  async function refreshTickets(username: string) {
    const nextTickets = await api.tickets(username)
    setTickets(nextTickets)
    setSelectedId((current) =>
      nextTickets.some((ticket) => ticket.id === current)
        ? current
        : (nextTickets[0]?.id ?? null),
    )
  }

  async function perform(action: () => Promise<unknown>) {
    if (!identity) return
    setSaving(true)
    setError('')
    try {
      await action()
      await refreshTickets(identity.username)
    } catch (actionError: unknown) {
      setError(errorMessage(actionError))
    } finally {
      setSaving(false)
    }
  }

  async function handleCreateTicket(event: FormEvent<HTMLFormElement>) {
    event.preventDefault()
    if (!identity) return
    await perform(async () => {
      await api.createTicket(identity.username, {
        service_id: Number(serviceId),
        title,
        description,
        expected_result: expectedResult,
        client_classification: clientClassification,
      })
      setTitle('')
      setDescription('')
      setExpectedResult('')
      setClientClassification('unsure')
    })
  }

  const canValue =
    isConsultant &&
    selectedTicket !== null &&
    ['in_valuation', 'internal_review'].includes(selectedTicket.status)

  return (
    <div className="app-shell">
      <header className="topbar">
        <div className="brand">
          <span className="brand-mark">C</span>
          <div>
            <strong>Consultoria</strong>
            <span>Espacio compartido</span>
          </div>
        </div>
        <div className="identity-picker">
          <label htmlFor="identity">Identidad local</label>
          <select
            id="identity"
            value={identity?.username ?? ''}
            onChange={(event) =>
              setIdentity(identities.find((item) => item.username === event.target.value) ?? null)
            }
          >
            {identities.map((item) => (
              <option key={item.username} value={item.username}>
                {item.display_name}
              </option>
            ))}
          </select>
        </div>
      </header>

      <main className="workspace">
        <aside className="sidebar">
          <div className="sidebar-heading">
            <div>
              <p className="eyebrow">Area de trabajo</p>
              <h1>Solicitudes</h1>
            </div>
            <span className="count">{tickets.length}</span>
          </div>
          {loading && <p className="muted">Cargando solicitudes...</p>}
          <div className="ticket-list">
            {tickets.map((ticket) => (
              <button
                className={`ticket-card ${ticket.id === selectedId ? 'selected' : ''}`}
                key={ticket.id}
                onClick={() => setSelectedId(ticket.id)}
                type="button"
              >
                <span className="ticket-card-top">
                  <span className="ticket-number">#{ticket.id}</span>
                  <span className={`status-dot ${ticket.status}`} />
                </span>
                <strong>{ticket.title}</strong>
                <span className="ticket-card-bottom">
                  {ticket.service}
                  <span>{statusLabels[ticket.status]}</span>
                </span>
              </button>
            ))}
            {!loading && tickets.length === 0 && (
              <p className="empty-state">No hay solicitudes en esta vista.</p>
            )}
          </div>

          {isRequester && (
            <form className="create-form" onSubmit={handleCreateTicket}>
              <p className="eyebrow">Nueva solicitud</p>
              {services.length > 1 && (
                <label>
                  Servicio
                  <select value={serviceId} onChange={(event) => setServiceId(event.target.value)}>
                    {services.map((service) => (
                      <option key={service.id} value={service.id}>
                        {service.name}
                      </option>
                    ))}
                  </select>
                </label>
              )}
              <label>
                Titulo
                <input
                  maxLength={200}
                  onChange={(event) => setTitle(event.target.value)}
                  required
                  value={title}
                />
              </label>
              <label>
                Descripcion
                <textarea
                  onChange={(event) => setDescription(event.target.value)}
                  required
                  rows={3}
                  value={description}
                />
              </label>
              <label>
                Resultado esperado <span className="optional">(opcional)</span>
                <textarea
                  onChange={(event) => setExpectedResult(event.target.value)}
                  rows={2}
                  value={expectedResult}
                />
              </label>
              <label>
                Clasificacion inicial
                <select
                  onChange={(event) =>
                    setClientClassification(event.target.value as Ticket['client_classification'])
                  }
                  value={clientClassification}
                >
                  <option value="unsure">No estoy seguro</option>
                  <option value="incident">Incidencia</option>
                  <option value="request">Peticion</option>
                </select>
              </label>
              <button className="button primary full" disabled={saving || !serviceId} type="submit">
                Crear solicitud
              </button>
            </form>
          )}
        </aside>

        <section className="content">
          {error && <div className="alert" role="alert">{error}</div>}
          {!selectedTicket ? (
            <div className="welcome-panel">
              <div className="welcome-icon">↗</div>
              <p className="eyebrow">Coordinacion de trabajo</p>
              <h2>Todo el contexto, en un solo lugar.</h2>
              <p>Selecciona una solicitud o crea una nueva para empezar.</p>
            </div>
          ) : (
            <>
              <div className="detail-heading">
                <div>
                  <p className="eyebrow">
                    {selectedTicket.service} <span className="separator">/</span> Solicitud #{selectedTicket.id}
                  </p>
                  <h2>{selectedTicket.title}</h2>
                </div>
                <span className={`status-pill ${selectedTicket.status}`}>
                  {statusLabels[selectedTicket.status]}
                </span>
              </div>

              <div className="detail-grid">
                <div className="main-column">
                  <article className="panel request-panel">
                    <div className="panel-heading">
                      <div>
                        <p className="eyebrow">Solicitud del cliente</p>
                        <span className="classification">
                          {classificationLabels[selectedTicket.client_classification]}
                        </span>
                      </div>
                      <span className="date">{new Date(selectedTicket.created_at).toLocaleDateString('es-ES')}</span>
                    </div>
                    <p className="body-copy">{selectedTicket.description}</p>
                    {selectedTicket.expected_result && (
                      <div className="expected">
                        <span>Resultado esperado</span>
                        <p>{selectedTicket.expected_result}</p>
                      </div>
                    )}
                    <div className="meta-row">
                      <span>Creado por <strong>{selectedTicket.created_by}</strong></span>
                      <span>Valorador <strong>{selectedTicket.assigned_valuer ?? 'Sin asignar'}</strong></span>
                    </div>
                  </article>

                  {(selectedTicket.consultant_classification || selectedTicket.scope) && (
                    <article className="panel package-panel">
                      <div className="panel-heading">
                        <div>
                          <p className="eyebrow">Paquete de valoracion</p>
                          <h3>{selectedTicket.consultant_classification === 'incident' ? 'Incidencia' : 'Peticion'}</h3>
                        </div>
                        {selectedTicket.estimated_hours && (
                          <div className="hours">
                            <strong>{selectedTicket.estimated_hours}</strong>
                            <span>horas estimadas</span>
                          </div>
                        )}
                      </div>
                      {selectedTicket.scope && <p className="body-copy">{selectedTicket.scope}</p>}
                      {selectedTicket.decision_reason && (
                        <div className="rejection-reason">
                          <strong>Motivo del rechazo</strong>
                          <p>{selectedTicket.decision_reason}</p>
                        </div>
                      )}
                    </article>
                  )}

                  {isManager && ['new', 'in_valuation'].includes(selectedTicket.status) && (
                    <article className="panel action-panel">
                      <p className="eyebrow">Asignacion</p>
                      <div className="inline-form">
                        <input
                          aria-label="Usuario valorador"
                          onChange={(event) => setValuerUsername(event.target.value)}
                          value={valuerUsername}
                        />
                        <button
                          className="button secondary"
                          disabled={saving || !valuerUsername.trim()}
                          onClick={() =>
                            perform(() =>
                              api.assignValuer(identity!.username, selectedTicket.id, valuerUsername),
                            )
                          }
                          type="button"
                        >
                          Asignar valorador
                        </button>
                      </div>
                    </article>
                  )}

                  {canValue && (
                    <article className="panel action-panel">
                      <p className="eyebrow">Valoracion interna</p>
                      <div className="valuation-grid">
                        <label>
                          Clasificacion consultora
                          <select
                            onChange={(event) =>
                              setConsultantClassification(event.target.value as 'incident' | 'request')
                            }
                            value={consultantClassification}
                          >
                            <option value="incident">Incidencia</option>
                            <option value="request">Peticion</option>
                          </select>
                        </label>
                        <label>
                          Horas estimadas
                          <input
                            min="0.01"
                            onChange={(event) => setEstimatedHours(event.target.value)}
                            step="0.25"
                            type="number"
                            value={estimatedHours || selectedTicket.estimated_hours || ''}
                          />
                        </label>
                      </div>
                      <label>
                        Alcance propuesto
                        <textarea
                          onChange={(event) => setScope(event.target.value)}
                          rows={3}
                          value={scope || selectedTicket.scope}
                        />
                      </label>
                      <button
                        className="button primary"
                        disabled={saving || !scope.trim() || !estimatedHours}
                        onClick={() =>
                          perform(() =>
                            api.submitValuation(identity!.username, selectedTicket.id, {
                              consultant_classification: consultantClassification,
                              scope,
                              estimated_hours: Number(estimatedHours),
                            }),
                          )
                        }
                        type="button"
                      >
                        Guardar valoracion
                      </button>
                    </article>
                  )}

                  {isManager && selectedTicket.status === 'internal_review' && (
                    <article className="panel action-panel">
                      <p className="eyebrow">Revision interna</p>
                      <p className="muted">Revisa la clasificacion, el alcance y las horas antes de compartir el paquete.</p>
                      <button
                        className="button primary"
                        disabled={saving}
                        onClick={() =>
                          perform(() => api.presentTicket(identity!.username, selectedTicket.id))
                        }
                        type="button"
                      >
                        Presentar al cliente
                      </button>
                    </article>
                  )}

                  {isApprover && selectedTicket.status === 'pending_client_approval' && (
                    <article className="panel action-panel decision-panel">
                      <p className="eyebrow">Decision del cliente</p>
                      <label>
                        Motivo (obligatorio si rechazas)
                        <textarea
                          onChange={(event) => setRejectionReason(event.target.value)}
                          rows={2}
                          value={rejectionReason}
                        />
                      </label>
                      <div className="button-row">
                        <button
                          className="button secondary"
                          disabled={saving || !rejectionReason.trim()}
                          onClick={() =>
                            perform(() =>
                              api.decideTicket(identity!.username, selectedTicket.id, {
                                approved: false,
                                reason: rejectionReason,
                              }),
                            )
                          }
                          type="button"
                        >
                          Rechazar paquete
                        </button>
                        <button
                          className="button primary"
                          disabled={saving}
                          onClick={() =>
                            perform(() =>
                              api.decideTicket(identity!.username, selectedTicket.id, {
                                approved: true,
                              }),
                            )
                          }
                          type="button"
                        >
                          Aprobar paquete
                        </button>
                      </div>
                    </article>
                  )}

                  {isConsultant && (
                    <article className="panel notes-panel">
                      <div className="panel-heading">
                        <div>
                          <p className="eyebrow">Solo consultora</p>
                          <h3>Notas internas</h3>
                        </div>
                        <span className="private-badge">Privado</span>
                      </div>
                      <MessageList messages={internalNotes} empty="Aun no hay notas internas." />
                      <form
                        className="message-form"
                        onSubmit={(event) => {
                          event.preventDefault()
                          if (!identity || !internalNote.trim()) return
                          void perform(async () => {
                            await api.addInternalNote(identity.username, selectedTicket.id, internalNote)
                            setInternalNote('')
                          })
                        }}
                      >
                        <textarea
                          aria-label="Nueva nota interna"
                          onChange={(event) => setInternalNote(event.target.value)}
                          placeholder="Anade contexto para el equipo..."
                          rows={2}
                          value={internalNote}
                        />
                        <button className="button secondary" disabled={saving || !internalNote.trim()} type="submit">
                          Anadir nota
                        </button>
                      </form>
                    </article>
                  )}

                  <article className="panel conversation-panel">
                    <div className="panel-heading">
                      <div>
                        <p className="eyebrow">Cliente y consultora</p>
                        <h3>Conversacion compartida</h3>
                      </div>
                    </div>
                    <MessageList
                      messages={selectedTicket.shared_comments}
                      empty="Todavia no hay comentarios. Usa este espacio para aclaraciones y acuerdos."
                    />
                    <form
                      className="message-form"
                      onSubmit={(event) => {
                        event.preventDefault()
                        if (!identity || !comment.trim()) return
                        void perform(async () => {
                          await api.addComment(identity.username, selectedTicket.id, comment)
                          setComment('')
                        })
                      }}
                    >
                      <textarea
                        aria-label="Nuevo comentario"
                        onChange={(event) => setComment(event.target.value)}
                        placeholder="Escribe un comentario compartido..."
                        rows={2}
                        value={comment}
                      />
                      <button className="button primary" disabled={saving || !comment.trim()} type="submit">
                        Enviar
                      </button>
                      {isConsultant &&
                        ['new', 'in_valuation'].includes(selectedTicket.status) && (
                          <button
                            className="button secondary"
                            disabled={saving || !comment.trim()}
                            onClick={() =>
                              perform(async () => {
                                await api.requestClarification(
                                  identity!.username,
                                  selectedTicket.id,
                                  comment,
                                )
                                setComment('')
                              })
                            }
                            type="button"
                          >
                            Solicitar aclaracion
                          </button>
                        )}
                    </form>
                  </article>

                  <article className="panel history-panel">
                    <p className="eyebrow">Trazabilidad</p>
                    <h3>Historial de etapas</h3>
                    <ol className="history-list">
                      {selectedTicket.history.map((item, index) => (
                        <li key={`${item.created_at}-${index}`}>
                          <span className="history-marker" />
                          <div>
                            <strong>{statusLabels[item.new_status]}</strong>
                            <span>
                              {item.changed_by ?? 'Sistema'} ·{' '}
                              {new Date(item.created_at).toLocaleString('es-ES')}
                            </span>
                          </div>
                        </li>
                      ))}
                    </ol>
                  </article>
                </div>
                <aside className="side-column">
                  <article className="panel summary-panel">
                    <p className="eyebrow">Resumen</p>
                    <dl>
                      <div><dt>Estado</dt><dd>{statusLabels[selectedTicket.status]}</dd></div>
                      <div><dt>Servicio</dt><dd>{selectedTicket.service}</dd></div>
                      <div><dt>Clasificacion cliente</dt><dd>{classificationLabels[selectedTicket.client_classification]}</dd></div>
                      <div><dt>Valorador</dt><dd>{selectedTicket.assigned_valuer ?? 'Sin asignar'}</dd></div>
                    </dl>
                  </article>
                </aside>
              </div>
            </>
          )}
        </section>
      </main>
    </div>
  )
}

function MessageList({ messages, empty }: { messages: TicketMessage[]; empty: string }) {
  if (!messages.length) return <p className="empty-message">{empty}</p>
  return (
    <div className="message-list">
      {messages.map((message) => (
        <div className="message" key={message.id}>
          <div className="message-avatar">{message.author.slice(0, 1).toUpperCase()}</div>
          <div className="message-content">
            <div className="message-meta">
              <strong>{message.author}</strong>
              <time>{new Date(message.created_at).toLocaleString('es-ES')}</time>
            </div>
            <p>{message.body}</p>
          </div>
        </div>
      ))}
    </div>
  )
}

export default App
