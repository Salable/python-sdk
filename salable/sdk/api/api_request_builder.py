from __future__ import annotations
from collections.abc import Callable
from kiota_abstractions.base_request_builder import BaseRequestBuilder
from kiota_abstractions.get_path_parameters import get_path_parameters
from kiota_abstractions.request_adapter import RequestAdapter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .ai.ai_request_builder import AiRequestBuilder
    from .api_keys.api_keys_request_builder import ApiKeysRequestBuilder
    from .carts.carts_request_builder import CartsRequestBuilder
    from .cart_items.cart_items_request_builder import CartItemsRequestBuilder
    from .checkout.checkout_request_builder import CheckoutRequestBuilder
    from .currency_options.currency_options_request_builder import CurrencyOptionsRequestBuilder
    from .destinations.destinations_request_builder import DestinationsRequestBuilder
    from .entitlements.entitlements_request_builder import EntitlementsRequestBuilder
    from .events.events_request_builder import EventsRequestBuilder
    from .event_attempts.event_attempts_request_builder import EventAttemptsRequestBuilder
    from .event_types.event_types_request_builder import EventTypesRequestBuilder
    from .grantees.grantees_request_builder import GranteesRequestBuilder
    from .groups.groups_request_builder import GroupsRequestBuilder
    from .line_items.line_items_request_builder import LineItemsRequestBuilder
    from .memberships.memberships_request_builder import MembershipsRequestBuilder
    from .meters.meters_request_builder import MetersRequestBuilder
    from .owners.owners_request_builder import OwnersRequestBuilder
    from .payment_integrations.payment_integrations_request_builder import PaymentIntegrationsRequestBuilder
    from .plans.plans_request_builder import PlansRequestBuilder
    from .prices.prices_request_builder import PricesRequestBuilder
    from .products.products_request_builder import ProductsRequestBuilder
    from .receipts.receipts_request_builder import ReceiptsRequestBuilder
    from .receipt_items.receipt_items_request_builder import ReceiptItemsRequestBuilder
    from .signing_keys.signing_keys_request_builder import SigningKeysRequestBuilder
    from .stripe.stripe_request_builder import StripeRequestBuilder
    from .subscriptions.subscriptions_request_builder import SubscriptionsRequestBuilder
    from .subscription_plans.subscription_plans_request_builder import SubscriptionPlansRequestBuilder
    from .subscription_plan_line_items.subscription_plan_line_items_request_builder import SubscriptionPlanLineItemsRequestBuilder
    from .tiers.tiers_request_builder import TiersRequestBuilder
    from .tier_tags.tier_tags_request_builder import TierTagsRequestBuilder
    from .tokens.tokens_request_builder import TokensRequestBuilder
    from .usage.usage_request_builder import UsageRequestBuilder
    from .usage_records.usage_records_request_builder import UsageRecordsRequestBuilder
    from .webhooks.webhooks_request_builder import WebhooksRequestBuilder

class ApiRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /api
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new ApiRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/api", path_parameters)
    
    @property
    def ai(self) -> AiRequestBuilder:
        """
        The ai property
        """
        from .ai.ai_request_builder import AiRequestBuilder

        return AiRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def api_keys(self) -> ApiKeysRequestBuilder:
        """
        The apiKeys property
        """
        from .api_keys.api_keys_request_builder import ApiKeysRequestBuilder

        return ApiKeysRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def cart_items(self) -> CartItemsRequestBuilder:
        """
        The cartItems property
        """
        from .cart_items.cart_items_request_builder import CartItemsRequestBuilder

        return CartItemsRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def carts(self) -> CartsRequestBuilder:
        """
        The carts property
        """
        from .carts.carts_request_builder import CartsRequestBuilder

        return CartsRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def checkout(self) -> CheckoutRequestBuilder:
        """
        The checkout property
        """
        from .checkout.checkout_request_builder import CheckoutRequestBuilder

        return CheckoutRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def currency_options(self) -> CurrencyOptionsRequestBuilder:
        """
        The currencyOptions property
        """
        from .currency_options.currency_options_request_builder import CurrencyOptionsRequestBuilder

        return CurrencyOptionsRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def destinations(self) -> DestinationsRequestBuilder:
        """
        The destinations property
        """
        from .destinations.destinations_request_builder import DestinationsRequestBuilder

        return DestinationsRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def entitlements(self) -> EntitlementsRequestBuilder:
        """
        The entitlements property
        """
        from .entitlements.entitlements_request_builder import EntitlementsRequestBuilder

        return EntitlementsRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def event_attempts(self) -> EventAttemptsRequestBuilder:
        """
        The eventAttempts property
        """
        from .event_attempts.event_attempts_request_builder import EventAttemptsRequestBuilder

        return EventAttemptsRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def event_types(self) -> EventTypesRequestBuilder:
        """
        The eventTypes property
        """
        from .event_types.event_types_request_builder import EventTypesRequestBuilder

        return EventTypesRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def events(self) -> EventsRequestBuilder:
        """
        The events property
        """
        from .events.events_request_builder import EventsRequestBuilder

        return EventsRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def grantees(self) -> GranteesRequestBuilder:
        """
        The grantees property
        """
        from .grantees.grantees_request_builder import GranteesRequestBuilder

        return GranteesRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def groups(self) -> GroupsRequestBuilder:
        """
        The groups property
        """
        from .groups.groups_request_builder import GroupsRequestBuilder

        return GroupsRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def line_items(self) -> LineItemsRequestBuilder:
        """
        The lineItems property
        """
        from .line_items.line_items_request_builder import LineItemsRequestBuilder

        return LineItemsRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def memberships(self) -> MembershipsRequestBuilder:
        """
        The memberships property
        """
        from .memberships.memberships_request_builder import MembershipsRequestBuilder

        return MembershipsRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def meters(self) -> MetersRequestBuilder:
        """
        The meters property
        """
        from .meters.meters_request_builder import MetersRequestBuilder

        return MetersRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def owners(self) -> OwnersRequestBuilder:
        """
        The owners property
        """
        from .owners.owners_request_builder import OwnersRequestBuilder

        return OwnersRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def payment_integrations(self) -> PaymentIntegrationsRequestBuilder:
        """
        The paymentIntegrations property
        """
        from .payment_integrations.payment_integrations_request_builder import PaymentIntegrationsRequestBuilder

        return PaymentIntegrationsRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def plans(self) -> PlansRequestBuilder:
        """
        The plans property
        """
        from .plans.plans_request_builder import PlansRequestBuilder

        return PlansRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def prices(self) -> PricesRequestBuilder:
        """
        The prices property
        """
        from .prices.prices_request_builder import PricesRequestBuilder

        return PricesRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def products(self) -> ProductsRequestBuilder:
        """
        The products property
        """
        from .products.products_request_builder import ProductsRequestBuilder

        return ProductsRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def receipt_items(self) -> ReceiptItemsRequestBuilder:
        """
        The receiptItems property
        """
        from .receipt_items.receipt_items_request_builder import ReceiptItemsRequestBuilder

        return ReceiptItemsRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def receipts(self) -> ReceiptsRequestBuilder:
        """
        The receipts property
        """
        from .receipts.receipts_request_builder import ReceiptsRequestBuilder

        return ReceiptsRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def signing_keys(self) -> SigningKeysRequestBuilder:
        """
        The signingKeys property
        """
        from .signing_keys.signing_keys_request_builder import SigningKeysRequestBuilder

        return SigningKeysRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def stripe(self) -> StripeRequestBuilder:
        """
        The stripe property
        """
        from .stripe.stripe_request_builder import StripeRequestBuilder

        return StripeRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def subscription_plan_line_items(self) -> SubscriptionPlanLineItemsRequestBuilder:
        """
        The subscriptionPlanLineItems property
        """
        from .subscription_plan_line_items.subscription_plan_line_items_request_builder import SubscriptionPlanLineItemsRequestBuilder

        return SubscriptionPlanLineItemsRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def subscription_plans(self) -> SubscriptionPlansRequestBuilder:
        """
        The subscriptionPlans property
        """
        from .subscription_plans.subscription_plans_request_builder import SubscriptionPlansRequestBuilder

        return SubscriptionPlansRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def subscriptions(self) -> SubscriptionsRequestBuilder:
        """
        The subscriptions property
        """
        from .subscriptions.subscriptions_request_builder import SubscriptionsRequestBuilder

        return SubscriptionsRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def tier_tags(self) -> TierTagsRequestBuilder:
        """
        The tierTags property
        """
        from .tier_tags.tier_tags_request_builder import TierTagsRequestBuilder

        return TierTagsRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def tiers(self) -> TiersRequestBuilder:
        """
        The tiers property
        """
        from .tiers.tiers_request_builder import TiersRequestBuilder

        return TiersRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def tokens(self) -> TokensRequestBuilder:
        """
        The tokens property
        """
        from .tokens.tokens_request_builder import TokensRequestBuilder

        return TokensRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def usage(self) -> UsageRequestBuilder:
        """
        The usage property
        """
        from .usage.usage_request_builder import UsageRequestBuilder

        return UsageRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def usage_records(self) -> UsageRecordsRequestBuilder:
        """
        The usageRecords property
        """
        from .usage_records.usage_records_request_builder import UsageRecordsRequestBuilder

        return UsageRecordsRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def webhooks(self) -> WebhooksRequestBuilder:
        """
        The webhooks property
        """
        from .webhooks.webhooks_request_builder import WebhooksRequestBuilder

        return WebhooksRequestBuilder(self.request_adapter, self.path_parameters)
    

