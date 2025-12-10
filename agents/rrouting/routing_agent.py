class RoutingAgent:
    """Routes captured information to the appropriate workflow or CRM endpoint."""

    def route(self, data):
        return {"status": "routed", "data": data}
