import argparse
import json
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
TREE_PATH = ROOT / "tree" / "reflection-tree.json"


class ReflectionAgent:
    def __init__(self, tree):
        self.tree = tree
        self.nodes = {node["id"]: node for node in tree["nodes"]}
        self.axes = tree["axes"]
        self.state = {
            "answers": {},
            "signals": {},
            "dominant": {},
            "summary": {}
        }

        for axis_id, axis_data in self.axes.items():
            self.state["signals"][axis_id] = {
                axis_data["leftLabel"]: 0,
                axis_data["rightLabel"]: 0
            }

    def apply_signals(self, option):
        for signal in option.get("signals", []):
            axis, pole = signal.split(":")
            self.state["signals"][axis][pole] += 1

    def compute_dominants(self):
        positive_count = 0

        for axis_id, axis_data in self.axes.items():
            left = axis_data["leftLabel"]
            right = axis_data["rightLabel"]
            left_score = self.state["signals"][axis_id][left]
            right_score = self.state["signals"][axis_id][right]

            if right_score > left_score:
                dominant = right
            elif left_score > right_score:
                dominant = left
            else:
                dominant = axis_data["tieBreaker"]

            if dominant == right:
                positive_count += 1

            self.state["dominant"][axis_id] = {
                "value": dominant,
                "label": axis_data["dominantLabels"][dominant],
                "summaryPhrase": axis_data["summaryPhrases"][dominant]
            }

        variant_text = ""
        for rule in self.tree.get("summaryRules", []):
            if rule.get("when", {}).get("positiveCountEquals") == positive_count:
                variant_text = rule["text"]
                break

        self.state["summary"]["variantText"] = variant_text

    def render_text(self, text):
        self.compute_dominants()

        def replace(match):
            key = match.group(1)

            if key.endswith(".answer"):
                node_id = key[:-7]
                return self.state["answers"].get(node_id, "")

            if key.startswith("axis"):
                axis_id, field = key.split(".", 1)
                axis_info = self.state["dominant"].get(axis_id, {})
                if field == "dominantLabel":
                    return axis_info.get("label", "")
                if field == "summaryPhrase":
                    return axis_info.get("summaryPhrase", "")

            if key == "summary.variantText":
                return self.state["summary"].get("variantText", "")

            return ""

        return re.sub(r"\{([^{}]+)\}", replace, text)

    def evaluate_match(self, match):
        if "answerEquals" in match:
            answer_rule = match["answerEquals"]
            answer = self.state["answers"].get(answer_rule["node"])
            return answer in answer_rule["values"]

        if "dominantEquals" in match:
            self.compute_dominants()
            dominant_rule = match["dominantEquals"]
            axis_id = dominant_rule["axis"]
            expected = dominant_rule["value"]
            actual = self.state["dominant"][axis_id]["value"]
            return actual == expected

        return False

    def choose_option(self, node, scripted_answers, transcript_lines):
        prompt = self.render_text(node["text"])
        transcript_lines.append(f"Agent: {prompt}")

        for index, option in enumerate(node["options"], start=1):
            transcript_lines.append(f"  {index}. {option['label']}")

        if scripted_answers is not None:
            if not scripted_answers:
                raise ValueError(f"No scripted answer left for node {node['id']}")
            desired = scripted_answers.pop(0).strip()
            chosen_index = None
            for index, option in enumerate(node["options"], start=1):
                if option["label"] == desired:
                    chosen_index = index
                    chosen_option = option
                    break
            if chosen_index is None:
                raise ValueError(f"Scripted answer '{desired}' not found for node {node['id']}")
            transcript_lines.append(f"User: {chosen_index}. {chosen_option['label']}")
            return chosen_option

        while True:
            raw = input("> ").strip()
            if raw.isdigit():
                idx = int(raw)
                if 1 <= idx <= len(node["options"]):
                    chosen_option = node["options"][idx - 1]
                    transcript_lines.append(f"User: {idx}. {chosen_option['label']}")
                    return chosen_option
            print("Please enter the number of one of the listed options.")

    def step(self, node_id, scripted_answers=None, transcript_lines=None):
        if transcript_lines is None:
            transcript_lines = []

        while node_id:
            node = self.nodes[node_id]
            node_type = node["type"]

            if node_type in {"start", "bridge", "reflection", "summary", "end"}:
                transcript_lines.append(f"Agent: {self.render_text(node['text'])}")
                node_id = node.get("target")
                continue

            if node_type == "question":
                option = self.choose_option(node, scripted_answers, transcript_lines)
                self.state["answers"][node["id"]] = option["label"]
                self.apply_signals(option)
                node_id = node.get("target")
                continue

            if node_type == "decision":
                routed = False
                for rule in node.get("rules", []):
                    if self.evaluate_match(rule["match"]):
                        node_id = rule["target"]
                        routed = True
                        break
                if not routed:
                    raise ValueError(f"No rule matched for decision node {node_id}")
                continue

            raise ValueError(f"Unsupported node type: {node_type}")

        return transcript_lines


def load_tree():
    with TREE_PATH.open("r", encoding="utf-8") as file:
        return json.load(file)


def main():
    parser = argparse.ArgumentParser(description="Run the deterministic Daily Reflection Tree agent.")
    parser.add_argument(
        "--answers",
        help="Comma-separated scripted answers by exact option label, in traversal order."
    )
    parser.add_argument(
        "--save-transcript",
        help="Optional path to save the produced transcript."
    )
    args = parser.parse_args()

    tree = load_tree()
    agent = ReflectionAgent(tree)

    scripted_answers = None
    if args.answers:
        scripted_answers = [item for item in args.answers.split(",") if item.strip()]

    transcript_lines = agent.step(tree["startId"], scripted_answers=scripted_answers, transcript_lines=[])
    output = "\n".join(transcript_lines)
    print(output)

    if args.save_transcript:
        output_path = Path(args.save_transcript)
        output_path.write_text(output + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
