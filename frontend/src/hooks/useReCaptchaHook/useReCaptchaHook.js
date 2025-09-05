import { useState, useEffect, useCallback } from 'react'

import { reCaptchaService } from '../../services'
import { reCaptchaScriptUrl } from '../../constants'


export function useReCaptchaHook(sitekey) {
    const [ isReCaptchaReady, setIsReCaptchaReady ] = useState(false)

    useEffect(() => {
        if (window.grecaptcha) {
            setIsReCaptchaReady(true)
        } else {
            const script = document.createElement('script')
            script.src = reCaptchaScriptUrl + sitekey
            script.async = true
            document.head.appendChild(script)
            script.onload = () => {setIsReCaptchaReady(true)}
        }
    }, [sitekey])

    const executeReCaptcha = useCallback(async (action) => {
        if (isReCaptchaReady && window.grecaptcha) {
            return await reCaptchaService.executeReCaptcha(sitekey, action)
        }
    })

    return executeReCaptcha
}
