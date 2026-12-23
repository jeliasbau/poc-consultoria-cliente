from django.contrib import admin

from .models import InternalNote, Service, ServiceMembership, SharedComment, Ticket, TicketHistory


admin.site.register((Service, ServiceMembership, Ticket, TicketHistory, SharedComment, InternalNote))
