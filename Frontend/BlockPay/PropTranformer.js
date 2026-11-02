export class PropTransformer {
  static parseStyleString(styleString) {
    const styleObj = {}
    const rules = styleString.split(";").filter(Boolean)

    for (const rule of rules) {
      const [key, value] = rule.split(":")
      if (key && value) {
        const camelKey = key
          .trim()
          .replace(/-([a-z])/g, g => g[1].toUpperCase())
        let val = value.trim()

        // Auto-cast dimension/numeric styles
        if (!isNaN(Number(val))) val = Number(val)
        styleObj[camelKey] = val
      }
    }
    return styleObj
  }

  static castValue(val) {
    if (val === "true") return true
    if (val === "false") return false
    if (!isNaN(Number(val)) && val.trim() !== "") return Number(val)
    return val
  }

  static hydrateAttributes(attributes, eventBroker) {
    if (!attributes) return {}
    const hydrated = {}

    for (const [key, value] of Object.entries(attributes)) {
      if (key === "style") {
        hydrated[key] = this.parseStyleString(value)
      } else if (key.startsWith("on") && eventBroker) {
        // Bind dynamic action strings to the event broker
        hydrated[key] = () => eventBroker.execute(value, { source: key })
      } else {
        hydrated[key] = this.castValue(value)
      }
    }

    return hydrated
  }
}
