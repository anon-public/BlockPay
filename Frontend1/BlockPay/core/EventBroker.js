export class UIActionBroker {
    actions = {}
      register(actionName, handler) {
    this.actions[actionName] = handler
}

 execute(actionName, payload) {
    if (this.actions[actionName]) {
      this.actions[actionName](payload)
    } else {
      console.warn(
        `[EventBroker] Attempted to execute unregistered action: "${actionName}"`
      )
    }
  }

}

