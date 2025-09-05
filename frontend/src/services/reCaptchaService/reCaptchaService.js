import api from '../../api'


export const reCaptchaService = {
    async executeReCaptcha(sitekey, action) {
        return await window.grecaptcha.execute(sitekey, {action})
    }
}
