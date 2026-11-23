
from collections.abc import Callable, Iterable
from logging import INFO, WARNING

from flwr.app import (
    ArrayRecord,
    ConfigRecord,
    Message,
    MessageType,
    MetricRecord,
    RecordDict,
)
from flwr.supercore import log

from flwr.serverapp.grid import Grid
from flwr.serverapp.strategy import FedAvg, Strategy
from flwr.serverapp.strategy.strategy_utils import (
    aggregate_arrayrecords,
    aggregate_metricrecords,
    sample_nodes,
    validate_message_reply_consistency,
)



class Personal(FedAvg):
    """Descrição dos parâmetros aqui"""

    class Personal(FedAvg):
        def __init__(
            self,
            K: int = 5,
            T0: int = 5,
            alpha: float = 0.5,
            tau: float = 1.0,
            n0: float = 1000.0,
            fraction_train: float = 1.0,
            fraction_evaluate: float = 1.0,
            min_train_nodes: int = 2,
            min_evaluate_nodes: int = 2,
            min_available_nodes: int = 2,
        ) -> None:
            super().__init__(
                fraction_train=fraction_train,
                fraction_evaluate=fraction_evaluate,
                min_train_nodes=min_train_nodes,
                min_evaluate_nodes=min_evaluate_nodes,
                min_available_nodes=min_available_nodes,
            )

            self.K = K
            self.T0 = T0
            self.alpha = alpha
            self.tau = tau
            self.n0 = n0

    def configure_train(
            self, server_round: int, arrays: ArrayRecord, config: ConfigRecord, grid: Grid
        ) -> Iterable[Message]:
        """Configure the next round of federated training."""

    def aggregate_train(
            self,
            server_round: int,
            replies: Iterable[Message],
        ) -> tuple[ArrayRecord | None, MetricRecord | None]:
            """Aggregate ArrayRecords and MetricRecords in the received Messages."""