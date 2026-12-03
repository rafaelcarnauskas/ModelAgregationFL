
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
            self.cluster_arrays = {}
            self.client_cluster = {}

    def configure_train(
            self, server_round: int, arrays: ArrayRecord, config: ConfigRecord, grid: Grid
        ) -> Iterable[Message]:
        """Configure the next round of federated training."""
        # Do not configure federated train if fraction_train is 0.
        if self.fraction_train == 0.0:
            return []
        # Sample nodes
        num_nodes = int(len(list(grid.get_node_ids())) * self.fraction_train)
        sample_size = max(num_nodes, self.min_train_nodes)
        node_ids, num_total = sample_nodes(grid, self.min_available_nodes, sample_size)
        log(
            INFO,
            "configure_train: Sampled %s nodes (out of %s)",
            len(node_ids),
            len(num_total),
        )
        for node_id in node_ids:
            cluster_id = self.client_cluster[node_id]

            message_config = ConfigRecord({
                "lr": config["lr"], #learning rate, se for mexer depois é aqui
                "server-round": server_round,
                "cluster-id": cluster_id,
            })

            message_record = RecordDict({
                self.arrayrecord_key: self.cluster_arrays[cluster_id],
                self.configrecord_key: message_config,
            })

        return self._construct_messages(message_record, node_ids, MessageType.TRAIN)
        

    def aggregate_train(
            self,
            server_round: int,
            replies: Iterable[Message],
        ) -> tuple[ArrayRecord | None, MetricRecord | None]:
            """Aggregate ArrayRecords and MetricRecords in the received Messages."""