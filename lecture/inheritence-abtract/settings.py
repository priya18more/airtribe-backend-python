from abc import ABC, abstractmethod

class BaseDownstreamService(ABC):

    @abstractmethod
    def ask_settings_data(self) -> dict:
        pass

class TaxDownstreamService(BaseDownstreamService):
    def ask_settings_data(self) -> dict:
        # here we are calling the API to get the tax settings data
        return { "taxSettings": {
                "taxPercentage": 0.1,
                "tax_type": "VAT",
                "tax_id": "1234567890",
            }
        }

class ReportingDownstreamService(BaseDownstreamService):
    def ask_settings_data(self) -> dict:
        # here we are calling the API to get the reporting settings data
        return { "reportingSettings": {
                "reporting_interval": "monthly",
                "reporting_email": "reporting@example.com",
            }
        }

class WorkflowDownstreamService(BaseDownstreamService):
    def ask_settings_data(self) -> dict:
        # here we are calling the API to get the workflow settings data
        return { "workflowSettings": {
                "workflow_id": "1234567890",
                "workflow_name": "Example Workflow",
            }
        }

class ProcessDownstreams:
    def process_downstreams(self, downstream_services: list[BaseDownstreamService]) -> list[dict]:
        results = list[dict]()
        for downstream in downstream_services:
            results.append(downstream.ask_settings_data())
        return results

process_downstreams = ProcessDownstreams()
results = process_downstreams.process_downstreams([TaxDownstreamService(), ReportingDownstreamService(), WorkflowDownstreamService()])
print(results)