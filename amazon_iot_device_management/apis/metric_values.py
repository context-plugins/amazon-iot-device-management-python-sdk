from __future__ import annotations

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    RFC3339DateTime,
    SecuredRawResponse,
    async_json_decoder,
    json_decoder,
    param,
    unwrap,
)
from ..errors.list_metric_values_error import ListMetricValuesErrorBody, list_metric_values_error_mapper
from ..models.enums.dimension_value_operator import DimensionValueOperatorOrStr
from ..models.list_metric_values_response import ListMetricValuesResponse
from ..server.server import Server


class MetricValues:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = MetricValuesWithRawResponse(client, server, auth)

    def list_metric_values(
        self,
        thing_name: str,
        metric_name: str,
        start_time: RFC3339DateTime,
        end_time: RFC3339DateTime,
        *,
        dimension_name: str | None = None,
        dimension_value_operator: DimensionValueOperatorOrStr | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListMetricValuesResponse:
        """Lists the values reported for an IoT Device Defender metric (device-side metric, cloud-side metric, or custom
        metric) by the given thing during the specified time period.

        Args:
            thing_name: The name of the thing for which security profile metric values are returned.
            metric_name: The name of the security profile metric for which values are returned.
            start_time: The start of the time period for which metric values are returned.
            end_time: The end of the time period for which metric values are returned.
            dimension_name: The dimension name.
            dimension_value_operator: The dimension value operator.
            max_results: The maximum number of results to return at one time.
            next_token: The token for the next set of results.
            x_amz_content_sha256: Value sent with the request.
            x_amz_date: Value sent with the request.
            x_amz_algorithm: Value sent with the request.
            x_amz_credential: Value sent with the request.
            x_amz_security_token: Value sent with the request.
            x_amz_signature: Value sent with the request.
            x_amz_signed_headers: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidRequestException ThrottlingException InternalFailureException ResourceNotFoundException
                ``error`` is ``Any | RawError``."""
        return unwrap(
            self._with_raw_response.list_metric_values(
                thing_name,
                metric_name,
                start_time,
                end_time,
                dimension_name=dimension_name,
                dimension_value_operator=dimension_value_operator,
                max_results=max_results,
                next_token=next_token,
                x_amz_content_sha256=x_amz_content_sha256,
                x_amz_date=x_amz_date,
                x_amz_algorithm=x_amz_algorithm,
                x_amz_credential=x_amz_credential,
                x_amz_security_token=x_amz_security_token,
                x_amz_signature=x_amz_signature,
                x_amz_signed_headers=x_amz_signed_headers,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> MetricValuesWithRawResponse:
        return self._with_raw_response


class AsyncMetricValues:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncMetricValuesWithRawResponse(client, server, auth)

    async def list_metric_values(
        self,
        thing_name: str,
        metric_name: str,
        start_time: RFC3339DateTime,
        end_time: RFC3339DateTime,
        *,
        dimension_name: str | None = None,
        dimension_value_operator: DimensionValueOperatorOrStr | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListMetricValuesResponse:
        """Lists the values reported for an IoT Device Defender metric (device-side metric, cloud-side metric, or custom
        metric) by the given thing during the specified time period.

        Args:
            thing_name: The name of the thing for which security profile metric values are returned.
            metric_name: The name of the security profile metric for which values are returned.
            start_time: The start of the time period for which metric values are returned.
            end_time: The end of the time period for which metric values are returned.
            dimension_name: The dimension name.
            dimension_value_operator: The dimension value operator.
            max_results: The maximum number of results to return at one time.
            next_token: The token for the next set of results.
            x_amz_content_sha256: Value sent with the request.
            x_amz_date: Value sent with the request.
            x_amz_algorithm: Value sent with the request.
            x_amz_credential: Value sent with the request.
            x_amz_security_token: Value sent with the request.
            x_amz_signature: Value sent with the request.
            x_amz_signed_headers: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidRequestException ThrottlingException InternalFailureException ResourceNotFoundException
                ``error`` is ``Any | RawError``."""
        return unwrap(
            await self._with_raw_response.list_metric_values(
                thing_name,
                metric_name,
                start_time,
                end_time,
                dimension_name=dimension_name,
                dimension_value_operator=dimension_value_operator,
                max_results=max_results,
                next_token=next_token,
                x_amz_content_sha256=x_amz_content_sha256,
                x_amz_date=x_amz_date,
                x_amz_algorithm=x_amz_algorithm,
                x_amz_credential=x_amz_credential,
                x_amz_security_token=x_amz_security_token,
                x_amz_signature=x_amz_signature,
                x_amz_signed_headers=x_amz_signed_headers,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncMetricValuesWithRawResponse:
        return self._with_raw_response


class MetricValuesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def list_metric_values(
        self,
        thing_name: str,
        metric_name: str,
        start_time: RFC3339DateTime,
        end_time: RFC3339DateTime,
        *,
        dimension_name: str | None = None,
        dimension_value_operator: DimensionValueOperatorOrStr | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListMetricValuesResponse, ListMetricValuesErrorBody]:
        """Lists the values reported for an IoT Device Defender metric (device-side metric, cloud-side metric, or custom
        metric) by the given thing during the specified time period.

        Args:
            thing_name: The name of the thing for which security profile metric values are returned.
            metric_name: The name of the security profile metric for which values are returned.
            start_time: The start of the time period for which metric values are returned.
            end_time: The end of the time period for which metric values are returned.
            dimension_name: The dimension name.
            dimension_value_operator: The dimension value operator.
            max_results: The maximum number of results to return at one time.
            next_token: The token for the next set of results.
            x_amz_content_sha256: Value sent with the request.
            x_amz_date: Value sent with the request.
            x_amz_algorithm: Value sent with the request.
            x_amz_credential: Value sent with the request.
            x_amz_security_token: Value sent with the request.
            x_amz_signature: Value sent with the request.
            x_amz_signed_headers: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/metric-values#thingName&metricName&startTime&endTime"),
            query_params=[
                param[str]("thingName", thing_name),
                param[str]("metricName", metric_name),
                param[RFC3339DateTime]("startTime", start_time),
                param[RFC3339DateTime]("endTime", end_time),
                param[str | None]("dimensionName", dimension_name),
                param[DimensionValueOperatorOrStr | None]("dimensionValueOperator", dimension_value_operator),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            headers=[
                param[str | None]("X-Amz-Content-Sha256", x_amz_content_sha256),
                param[str | None]("X-Amz-Date", x_amz_date),
                param[str | None]("X-Amz-Algorithm", x_amz_algorithm),
                param[str | None]("X-Amz-Credential", x_amz_credential),
                param[str | None]("X-Amz-Security-Token", x_amz_security_token),
                param[str | None]("X-Amz-Signature", x_amz_signature),
                param[str | None]("X-Amz-SignedHeaders", x_amz_signed_headers),
            ],
            auth_scheme=self._auth.hmac,
            decoder=json_decoder[ListMetricValuesResponse],
            error_mapper=list_metric_values_error_mapper,
            request_options=request_options,
        )


class AsyncMetricValuesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def list_metric_values(
        self,
        thing_name: str,
        metric_name: str,
        start_time: RFC3339DateTime,
        end_time: RFC3339DateTime,
        *,
        dimension_name: str | None = None,
        dimension_value_operator: DimensionValueOperatorOrStr | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        x_amz_content_sha256: str | None = None,
        x_amz_date: str | None = None,
        x_amz_algorithm: str | None = None,
        x_amz_credential: str | None = None,
        x_amz_security_token: str | None = None,
        x_amz_signature: str | None = None,
        x_amz_signed_headers: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListMetricValuesResponse, ListMetricValuesErrorBody]:
        """Lists the values reported for an IoT Device Defender metric (device-side metric, cloud-side metric, or custom
        metric) by the given thing during the specified time period.

        Args:
            thing_name: The name of the thing for which security profile metric values are returned.
            metric_name: The name of the security profile metric for which values are returned.
            start_time: The start of the time period for which metric values are returned.
            end_time: The end of the time period for which metric values are returned.
            dimension_name: The dimension name.
            dimension_value_operator: The dimension value operator.
            max_results: The maximum number of results to return at one time.
            next_token: The token for the next set of results.
            x_amz_content_sha256: Value sent with the request.
            x_amz_date: Value sent with the request.
            x_amz_algorithm: Value sent with the request.
            x_amz_credential: Value sent with the request.
            x_amz_security_token: Value sent with the request.
            x_amz_signature: Value sent with the request.
            x_amz_signed_headers: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/metric-values#thingName&metricName&startTime&endTime"),
            query_params=[
                param[str]("thingName", thing_name),
                param[str]("metricName", metric_name),
                param[RFC3339DateTime]("startTime", start_time),
                param[RFC3339DateTime]("endTime", end_time),
                param[str | None]("dimensionName", dimension_name),
                param[DimensionValueOperatorOrStr | None]("dimensionValueOperator", dimension_value_operator),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            headers=[
                param[str | None]("X-Amz-Content-Sha256", x_amz_content_sha256),
                param[str | None]("X-Amz-Date", x_amz_date),
                param[str | None]("X-Amz-Algorithm", x_amz_algorithm),
                param[str | None]("X-Amz-Credential", x_amz_credential),
                param[str | None]("X-Amz-Security-Token", x_amz_security_token),
                param[str | None]("X-Amz-Signature", x_amz_signature),
                param[str | None]("X-Amz-SignedHeaders", x_amz_signed_headers),
            ],
            auth_scheme=self._auth.hmac,
            decoder=async_json_decoder[ListMetricValuesResponse],
            error_mapper=list_metric_values_error_mapper,
            request_options=request_options,
        )
