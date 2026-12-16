from __future__ import annotations
from collections.abc import Callable
from kiota_abstractions.base_request_builder import BaseRequestBuilder
from kiota_abstractions.get_path_parameters import get_path_parameters
from kiota_abstractions.request_adapter import RequestAdapter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .onboarding.onboarding_request_builder import OnboardingRequestBuilder

class PaymentIntegrationsItemRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /api/payment-integrations/{id}
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new PaymentIntegrationsItemRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/api/payment-integrations/{id}", path_parameters)
    
    @property
    def onboarding(self) -> OnboardingRequestBuilder:
        """
        The onboarding property
        """
        from .onboarding.onboarding_request_builder import OnboardingRequestBuilder

        return OnboardingRequestBuilder(self.request_adapter, self.path_parameters)
    

