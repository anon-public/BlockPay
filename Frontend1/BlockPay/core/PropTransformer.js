export class PropTransformer {
    static parseStyleString(styleString) {
        const styleobj = {}
        const rules = styleString.split(';').filter(Boolean)


        for (const rule of rules) {
            const [key,value] = rule.split(':')
            if (key && value){
                const camelKey = key.trim().replace(/-([a-z])/g, g => g[1].toUpperCase())
                let val = value.trim()


                if(!isNaN(NumberZ(val))) val = Number(val)
                styleobj[camelKey] = val
            }
        }
        return styleobj
    }
    static castValue(val) {
        if (val === "true") return true
        if (val === "false") return false
        if (!isNaN(Number(val)) && val.trim() !== "") return Number(val)
        return val
    }

    static hydratedAtributes(att, eventBroker) {
        if (!att) return {}
        const hydrated = {}

        for (const [key,value] of Object.entries(att)){
            if (key === 'style') {
                hydrated[key] = this.parseStyleString(value)

            } else if (key.startsWith('on') && eventBroker) {
                hydrated[key] = () => eventBroker.execute(value, {source: key})
            } else {
                hydrated[key] = this.castValue(value)
            }
        }
        return hydrated
    }


}