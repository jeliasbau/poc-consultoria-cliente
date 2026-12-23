from django.urls import path

from .views import (
    ClientDecisionView,
    DemoIdentitiesView,
    InternalNotesView,
    PresentTicketView,
    RequestClarificationView,
    ServiceListView,
    SharedCommentsView,
    TicketAssignmentView,
    TicketCollectionView,
    TicketDetailView,
    TicketValuationView,
)

app_name = "workflow"

urlpatterns = [
    path("demo-identities/", DemoIdentitiesView.as_view(), name="demo-identities"),
    path("services/", ServiceListView.as_view(), name="services"),
    path("tickets/", TicketCollectionView.as_view(), name="tickets"),
    path("tickets/<int:ticket_id>/", TicketDetailView.as_view(), name="ticket-detail"),
    path(
        "tickets/<int:ticket_id>/comments/",
        SharedCommentsView.as_view(),
        name="ticket-comments",
    ),
    path(
        "tickets/<int:ticket_id>/request-clarification/",
        RequestClarificationView.as_view(),
        name="ticket-request-clarification",
    ),
    path(
        "tickets/<int:ticket_id>/internal-notes/",
        InternalNotesView.as_view(),
        name="ticket-internal-notes",
    ),
    path(
        "tickets/<int:ticket_id>/assignment/",
        TicketAssignmentView.as_view(),
        name="ticket-assignment",
    ),
    path(
        "tickets/<int:ticket_id>/valuation/",
        TicketValuationView.as_view(),
        name="ticket-valuation",
    ),
    path(
        "tickets/<int:ticket_id>/present/",
        PresentTicketView.as_view(),
        name="ticket-present",
    ),
    path(
        "tickets/<int:ticket_id>/decision/",
        ClientDecisionView.as_view(),
        name="ticket-client-decision",
    ),
]
