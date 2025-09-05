import api from '../../api'


export const reCaptchaService = {
    async executeReCaptcha(sitekey, action) {
        return window.grecaptcha.execute(sitekey, {action})
    }
}
