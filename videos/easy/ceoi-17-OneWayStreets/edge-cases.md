# Edge-case checklist

- Request endpoints inside the same compressed component.
- Bridge with no request crossing its cut.
- Multiple requests forcing the same direction.
- Requests whose paths share only a prefix or suffix.
- Disconnected original components with independent requests.
- Parallel roads, which prevent either copy from being a bridge.
- Self-loop roads, always classified `B`.
- Input endpoint order opposite the rooted-tree direction.
- Maximum `N = M = P = 100000` without recursion.
