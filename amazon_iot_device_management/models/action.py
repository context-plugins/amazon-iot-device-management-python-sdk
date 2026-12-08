from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cloudwatch_alarm import CloudwatchAlarm, CloudwatchAlarmDict
from .cloudwatch_logs import CloudwatchLogs, CloudwatchLogsDict
from .cloudwatch_metric import CloudwatchMetric, CloudwatchMetricDict
from .dynamo_d_bv2 import DynamoDBv2, DynamoDBv2Dict
from .dynamo_db import DynamoDb, DynamoDbDict
from .elasticsearch import Elasticsearch, ElasticsearchDict
from .firehose import Firehose, FirehoseDict
from .http import Http, HttpDict
from .iot_analytics import IotAnalytics, IotAnalyticsDict
from .iot_events import IotEvents, IotEventsDict
from .iot_site_wise import IotSiteWise, IotSiteWiseDict
from .kafka import Kafka, KafkaDict
from .kinesis import Kinesis, KinesisDict
from .lambda_model import LambdaModel, LambdaModelDict
from .location import Location, LocationDict
from .open_search import OpenSearch, OpenSearchDict
from .republish import Republish, RepublishDict
from .s3 import S3, S3Dict
from .salesforce import Salesforce, SalesforceDict
from .sns import Sns, SnsDict
from .sqs import Sqs, SqsDict
from .step_functions import StepFunctions, StepFunctionsDict
from .timestream import Timestream, TimestreamDict


class Action(SdkBaseModel):
    """Describes the actions associated with a rule."""

    dynamo_db: Optional[DynamoDb] = Field(default=UNSET, alias="dynamoDB")
    dynamo_d_bv2: Optional[DynamoDBv2] = Field(default=UNSET, alias="dynamoDBv2")
    lambda_: Optional[LambdaModel] = Field(default=UNSET, alias="lambda")
    sns: Optional[Sns] = UNSET
    sqs: Optional[Sqs] = UNSET
    kinesis: Optional[Kinesis] = UNSET
    republish: Optional[Republish] = UNSET
    s3: Optional[S3] = UNSET
    firehose: Optional[Firehose] = UNSET
    cloudwatch_metric: Optional[CloudwatchMetric] = Field(default=UNSET, alias="cloudwatchMetric")
    cloudwatch_alarm: Optional[CloudwatchAlarm] = Field(default=UNSET, alias="cloudwatchAlarm")
    cloudwatch_logs: Optional[CloudwatchLogs] = Field(default=UNSET, alias="cloudwatchLogs")
    elasticsearch: Optional[Elasticsearch] = UNSET
    salesforce: Optional[Salesforce] = UNSET
    iot_analytics: Optional[IotAnalytics] = Field(default=UNSET, alias="iotAnalytics")
    iot_events: Optional[IotEvents] = Field(default=UNSET, alias="iotEvents")
    iot_site_wise: Optional[IotSiteWise] = Field(default=UNSET, alias="iotSiteWise")
    step_functions: Optional[StepFunctions] = Field(default=UNSET, alias="stepFunctions")
    timestream: Optional[Timestream] = UNSET
    http: Optional[Http] = UNSET
    kafka: Optional[Kafka] = UNSET
    open_search: Optional[OpenSearch] = Field(default=UNSET, alias="openSearch")
    location: Optional[Location] = UNSET


class ActionDict(TypedDict):
    dynamo_db: NotRequired[DynamoDbDict]
    dynamo_d_bv2: NotRequired[DynamoDBv2Dict]
    lambda_: NotRequired[LambdaModelDict]
    sns: NotRequired[SnsDict]
    sqs: NotRequired[SqsDict]
    kinesis: NotRequired[KinesisDict]
    republish: NotRequired[RepublishDict]
    s3: NotRequired[S3Dict]
    firehose: NotRequired[FirehoseDict]
    cloudwatch_metric: NotRequired[CloudwatchMetricDict]
    cloudwatch_alarm: NotRequired[CloudwatchAlarmDict]
    cloudwatch_logs: NotRequired[CloudwatchLogsDict]
    elasticsearch: NotRequired[ElasticsearchDict]
    salesforce: NotRequired[SalesforceDict]
    iot_analytics: NotRequired[IotAnalyticsDict]
    iot_events: NotRequired[IotEventsDict]
    iot_site_wise: NotRequired[IotSiteWiseDict]
    step_functions: NotRequired[StepFunctionsDict]
    timestream: NotRequired[TimestreamDict]
    http: NotRequired[HttpDict]
    kafka: NotRequired[KafkaDict]
    open_search: NotRequired[OpenSearchDict]
    location: NotRequired[LocationDict]
