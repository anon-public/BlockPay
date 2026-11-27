import { memo, Component } from "react";
import { Text } from "react-native";
import { registry } from "./registry";
import { C } from "../theme";

// One failing node degrades alone instead of crashing the whole screen.
class Guard extends Component {
  state = { bad: false };
  static getDerivedStateFromError() { return { bad: true }; }
  componentDidCatch(e) { console.warn(`Render failed: ${this.props.type}`, e); }
  render() {
    if (!this.state.bad) return this.props.children;
    return __DEV__ ? <Text style={{ color: C.bad }}>{`Broken: ${this.props.type}`}</Text> : null;
  }
}

export const Render = memo(function Render({ node }) {
  const Comp = registry[node.type];
  return (
    <Guard type={node.type}>
      <Comp {...node.props}>
        {node.children.map((n, i) => <Render key={i} node={n} />)}
      </Comp>
    </Guard>
  );
});
