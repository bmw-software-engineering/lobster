# LOBSTER - Lightweight Open BMW Software Traceability Evidence Report
# Copyright (C) 2026 Bayerische Motoren Werke Aktiengesellschaft (BMW AG)
#
# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU Affero General Public License as
# published by the Free Software Foundation, either version 3 of the
# License, or (at your option) any later version.
#
# This program is distributed in the hope that it will be useful, but
# WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU
# Affero General Public License for more details.
#
# You should have received a copy of the GNU Affero General Public
# License along with this program. If not, see
# <https://www.gnu.org/licenses/>.

import unittest
import xml.etree.ElementTree as ET

from lobster.common.policy_graph import (
    PolicyEdge,
    PolicyNode,
    compute_layers,
    render_svg,
)


class PolicyGraphTest(unittest.TestCase):
    def test_nodes_are_placed_by_longest_path(self):
        """Place nodes by the longest directed path from a root."""
        # lobster-trace: core_html_report_req.Policy_Graph_Layers
        layers = compute_layers(
            ["root", "short", "middle", "deep"],
            [
                PolicyEdge("root", "short"),
                PolicyEdge("root", "middle"),
                PolicyEdge("middle", "deep"),
            ],
        )
        self.assertEqual(layers, [["root"], ["short", "middle"], ["deep"]])

    def test_cycle_edges_do_not_extend_layer_depth(self):
        """Ignore cycle-closing edges when calculating layer depth."""
        # lobster-trace: core_html_report_req.Policy_Graph_Layers
        edges = [PolicyEdge("a", "b"), PolicyEdge("b", "a")]
        self.assertEqual(compute_layers(["a", "b"], edges), [["a"], ["b"]])

    def test_isolated_nodes_share_the_root_layer(self):
        """Place disconnected nodes in the root layer."""
        # lobster-trace: core_html_report_req.Policy_Graph_Layers
        self.assertEqual(compute_layers(["a", "b"], []), [["a", "b"]])

    def test_deep_linear_graph_is_layered_without_recursion_failures(self):
        """Handle very deep acyclic graphs without recursive traversal."""
        # lobster-trace: core_html_report_req.Policy_Graph_Layers
        node_count = 1500
        identifiers = [f"n{i}" for i in range(node_count)]
        edges = [
            PolicyEdge(identifiers[i], identifiers[i + 1])
            for i in range(node_count - 1)
        ]
        layers = compute_layers(identifiers, edges)
        self.assertEqual(len(layers), node_count)
        self.assertEqual(layers[0], ["n0"])
        self.assertEqual(layers[-1], [f"n{node_count - 1}"])

    def test_all_nodes_use_the_same_box_design_and_accent_color(self):
        """Use identical box geometry and one shared accent stripe color."""
        # lobster-trace: core_html_report_req.Policy_Graph_Node_Shapes
        nodes = [
            PolicyNode("a", "Requirements"),
            PolicyNode("b", "Implementation"),
            PolicyNode("c", "Activity"),
        ]
        root = ET.fromstring(render_svg(nodes, []))
        rectangles = root.findall("{http://www.w3.org/2000/svg}rect")
        boxes = rectangles[::2]
        stripes = rectangles[1::2]
        self.assertEqual(len(boxes), len(nodes))
        self.assertEqual(len({box.get("rx") for box in boxes}), 1)
        self.assertEqual(len({box.get("height") for box in boxes}), 1)
        self.assertEqual(len({box.get("fill") for box in boxes}), 1)
        self.assertEqual({stripe.get("fill") for stripe in stripes}, {"#719fbd"})

    def test_node_labels_are_bold(self):
        """Emphasize node labels in the SVG."""
        # lobster-trace: core_html_report_req.Policy_Graph_Node_Labels
        root = ET.fromstring(render_svg([PolicyNode("a", "Label")], []))
        label = next(
            text for text in root.findall("{http://www.w3.org/2000/svg}text")
            if text.text == "Label"
        )
        self.assertEqual(label.get("font-weight"), "bold")

    def test_node_details_are_below_and_less_prominent(self):
        """Show details below labels in smaller, regular-weight text."""
        # lobster-trace: core_html_report_req.Policy_Graph_Node_Details
        root = ET.fromstring(
            render_svg([PolicyNode("a", "Label", detail="Detail")], [])
        )
        texts = root.findall("{http://www.w3.org/2000/svg}text")
        label = next(text for text in texts if text.text == "Label")
        detail = next(text for text in texts if text.text == "Detail")
        self.assertGreater(float(detail.get("y")), float(label.get("y")))
        self.assertGreater(
            float(label.get("font-size")), float(detail.get("font-size"))
        )
        self.assertNotEqual(detail.get("font-weight"), "bold")

    def test_empty_node_details_are_omitted(self):
        """Omit detail text when a node has no detail."""
        # lobster-trace: core_html_report_req.Policy_Graph_Node_Details
        root = ET.fromstring(render_svg([PolicyNode("a", "Label")], []))
        texts = root.findall("{http://www.w3.org/2000/svg}text")
        self.assertEqual([text.text for text in texts], ["Label"])

    def test_nonempty_href_wraps_node_in_anchor(self):
        """Link a node when it has an href."""
        # lobster-trace: core_html_report_req.Policy_Graph_Node_Hrefs
        root = ET.fromstring(
            render_svg([PolicyNode("a", "Label", href="#section-a")], [])
        )
        anchor = root.find(".//{http://www.w3.org/2000/svg}a")
        self.assertEqual(anchor.get("href"), "#section-a")

    def test_empty_href_does_not_wrap_node_in_anchor(self):
        """Leave a node unlinked when it has no href."""
        # lobster-trace: core_html_report_req.Policy_Graph_Node_Hrefs
        root = ET.fromstring(render_svg([PolicyNode("a", "Label")], []))
        self.assertIsNone(root.find(".//{http://www.w3.org/2000/svg}a"))

    def test_node_text_is_xml_escaped(self):
        """Escape XML-special characters in labels and details."""
        # lobster-trace: core_html_report_req.Policy_Graph_Text_Escaping
        svg = render_svg(
            [PolicyNode("a", "<label>&", detail="<detail>&")], []
        )
        self.assertIn("&lt;label&gt;&amp;", svg)
        self.assertIn("&lt;detail&gt;&amp;", svg)
        ET.fromstring(svg)

    def test_href_is_escaped_as_an_attribute(self):
        """Keep special characters in hrefs within the attribute value."""
        # lobster-trace: core_html_report_req.Policy_Graph_Href_Escaping
        href = '#section" onclick="bad'
        root = ET.fromstring(
            render_svg([PolicyNode("a", "Label", href=href)], [])
        )
        anchor = root.find(".//{http://www.w3.org/2000/svg}a")
        self.assertEqual(anchor.get("href"), href)
        self.assertEqual(len(anchor.attrib), 1)

    def test_edges_with_unknown_endpoints_are_omitted(self):
        """Render only edges whose endpoints are present in the node list."""
        # lobster-trace: core_html_report_req.Policy_Graph_Edge_Selection
        root = ET.fromstring(
            render_svg(
                [PolicyNode("a", "A"), PolicyNode("b", "B")],
                [PolicyEdge("a", "b"), PolicyEdge("a", "missing")],
            )
        )
        self.assertEqual(len(root.findall(".//*[@marker-end]")), 1)

    def test_edges_are_straight_and_have_arrowheads(self):
        """Draw edges as straight segments with arrowheads."""
        # lobster-trace: core_html_report_req.Policy_Graph_Edge_Rendering
        root = ET.fromstring(
            render_svg(
                [PolicyNode("a", "A"), PolicyNode("b", "B")],
                [PolicyEdge("a", "b")],
            )
        )
        arrow = root.find(".//*[@marker-end]")
        self.assertIn(" L ", arrow.get("d"))
        self.assertNotRegex(arrow.get("d"), r"[CQ]")
        self.assertEqual(arrow.get("marker-end"), "url(#policy-arrow)")

    def test_cycle_edges_are_dashed(self):
        """Render cycle-closing edges with a dashed line."""
        # lobster-trace: core_html_report_req.Policy_Graph_Cycle_Edges
        root = ET.fromstring(
            render_svg(
                [PolicyNode("a", "A"), PolicyNode("b", "B")],
                [
                    PolicyEdge("a", "b"),
                    PolicyEdge("b", "a"),
                    PolicyEdge("a", "a"),
                ],
            )
        )
        arrows = root.findall(".//*[@marker-end]")
        dashed = [arrow for arrow in arrows if arrow.get("stroke-dasharray")]
        self.assertEqual(len(arrows), 3)
        self.assertEqual(len(dashed), 2)

    def test_coverage_is_rounded_and_clamped(self):
        """Display coverage as a whole percent within the supported range."""
        # lobster-trace: core_html_report_req.Policy_Graph_Node_Coverage
        coverage_cases = [(66.7, "67%"), (125.0, "100%"), (-5.0, "0%")]
        for ratio, expected_text in coverage_cases:
            with self.subTest(ratio=ratio):
                root = ET.fromstring(
                    render_svg([PolicyNode("a", "A", ratio=ratio)], [])
                )
                texts = root.findall("{http://www.w3.org/2000/svg}text")
                self.assertIn(expected_text, [text.text for text in texts])

    def test_coverage_gauge_is_omitted_when_ratio_is_missing(self):
        """Omit the coverage gauge when no ratio is supplied."""
        # lobster-trace: core_html_report_req.Policy_Graph_Node_Coverage
        root = ET.fromstring(render_svg([PolicyNode("a", "A")], []))
        self.assertEqual(root.findall("{http://www.w3.org/2000/svg}circle"), [])

    def test_layout_direction_can_be_selected(self):
        """Use vertical layout by default and horizontal layout when requested."""
        # lobster-trace: core_html_report_req.Policy_Graph_Direction
        nodes = [PolicyNode("a", "A"), PolicyNode("b", "B"), PolicyNode("c", "C")]
        edges = [PolicyEdge("a", "b"), PolicyEdge("b", "c")]
        vertical = ET.fromstring(render_svg(nodes, edges))
        horizontal = ET.fromstring(render_svg(nodes, edges, vertical=False))
        self.assertGreater(
            float(vertical.get("height")), float(vertical.get("width"))
        )
        self.assertGreater(
            float(horizontal.get("width")), float(horizontal.get("height"))
        )

    def test_svg_is_deterministic(self):
        """Return identical SVG for identical graph inputs."""
        # lobster-trace: core_html_report_req.Policy_Graph_Deterministic
        nodes = [PolicyNode("a", "A"), PolicyNode("b", "B")]
        edges = [PolicyEdge("a", "b")]
        self.assertEqual(render_svg(nodes, edges), render_svg(nodes, edges))

    def test_svg_has_accessible_image_metadata(self):
        """Expose the SVG title and image semantics to assistive technology."""
        # lobster-trace: core_html_report_req.Policy_Graph_Svg_Accessibility
        root = ET.fromstring(render_svg([], []))
        title = root.find("{http://www.w3.org/2000/svg}title")
        self.assertEqual(title.text, "LOBSTER Tracing Policy")
        self.assertEqual(root.get("role"), "img")
        self.assertEqual(root.get("aria-label"), "LOBSTER Tracing Policy")


if __name__ == "__main__":
    unittest.main()
