const handlers = {};
export const broker = {
  on: (name, fn) => { handlers[name] = fn; },
  fire(name, payload) {
    const fn = handlers[name];
    if (!fn) { console.warn(`Unregistered action: ${name}`); return; }
    return fn(payload);
  },
};
