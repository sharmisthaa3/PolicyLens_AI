import networkx as nx
from pyvis.network import Network
import os


class KnowledgeGraphBuilder:

    def __init__(self):

        self.graph = nx.Graph()

    # -----------------------------------------
    # Build Graph
    # -----------------------------------------

    def build(self, parsed_policies):

        for item in parsed_policies:

            policy = item["policy"]

            subject = item["subject"]

            action = item["action"]

            priority = item["priority"]

            # Policy node
            self.graph.add_node(
                policy,
                color="#2563eb",
                size=25
            )

            # Subject node
            if subject != "":

                self.graph.add_node(
                    subject,
                    color="#16a34a",
                    size=18
                )

                self.graph.add_edge(
                    policy,
                    subject,
                    title="Applies To"
                )

            # Action node
            self.graph.add_node(
                action,
                color="#f59e0b",
                size=15
            )

            self.graph.add_edge(
                policy,
                action,
                title=priority
            )

        return self.graph

    # -----------------------------------------
    # Export HTML
    # -----------------------------------------

    def save_html(self, output_path):

        net = Network(

            height="700px",

            width="100%",

            bgcolor="#08111d",

            font_color="white"

        )

        net.from_nx(self.graph)

        net.save_graph(output_path)

        return output_path


# ==========================================
# Public Function
# ==========================================

def generate_graph(parsed_policies, output_path):

    builder = KnowledgeGraphBuilder()

    builder.build(parsed_policies)

    return builder.save_html(output_path)