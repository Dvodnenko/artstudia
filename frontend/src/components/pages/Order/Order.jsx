import { useContext, useState } from "react";
import { useNavigate } from 'react-router-dom'

import OrderForm from "../../elements/OrderForm/OrderForm";
import OrderItem from "../../elements/OrderItem/OrderItem";

import { OrderContext } from "../../../context/OrderContext";
import { useReCaptchaHook } from "../../../hooks";

import { validateName, validatePhoneNumber } from '../../../utils/validation'

import api from "../../../api";
import settings from '../../../config'

import './Order.css'


function Order() {
	const navigate = useNavigate()

	const executeReCaptcha = useReCaptchaHook(settings.ReCaptchaSiteKey)

	const {
		title,
		price,
		currency,

		phoneNumber,
		firstName,
		lastName,

		selectedLocality,
		selectedPoint,
		weight,
		description,

		items,
		setOrderError,
		setLoadingOrder,

		TTN,
		setTTN,
	} = useContext(OrderContext)

    function handleSubmit(event) {
		event.preventDefault()
		
		const createOrder = async () => {

			setLoadingOrder(true)

			const recaptchaToken = await executeReCaptcha('order')

			const apiDataValidation = [
				{ condition: !weight, message: 'Вага товару не визначена' },
				{ condition: !description, message: 'Опис товару не визначений' },
				{ condition: price.length === 0, message: 'Ціна товару не визначена' },
				{ condition: currency.length === 0,mmessage: 'Валюта ціни товару не визначена' },
				{ condition: title.length === 0, message: 'Назва товару не визначена' },
				{ condition: !items, message: 'Інформація про товар не визначена' }
			]

			let failedValidation = apiDataValidation.find(v => v.condition)
			if ( failedValidation ) {
				console.log(failedValidation.message)
				setLoadingOrder(false)
				navigate('/')
			}
			const shippingValidations = [
				{ condition: !selectedLocality, message: 'Населений пункт для доставки не обраний' },
				{ condition: !selectedPoint, message: 'Адреса доставки не обрана' }
			]
			failedValidation = shippingValidations.find(v => v.condition)
			if ( failedValidation ) {}
			else {
				const contactValidations = [
					{ condition: phoneNumber, message: validatePhoneNumber(phoneNumber) },
					{ condition: firstName, message: validateName(firstName) },
					{ condition: lastName, message: validateName(lastName) },
				]
				failedValidation = contactValidations.find(v => {
					if (v.message.length > 0) {
						return true
					}
				})
			}
			if ( failedValidation ) {
				setOrderError(failedValidation.message)
				setLoadingOrder(false)
				return
			}

			const orderData = {
				recaptchaToken: recaptchaToken,
				weight: weight,
				description: description,
				cost: price,
				cityRecipient: selectedLocality.cityRef,
				recipientAddress: selectedPoint.ref,
				recipientPhone: phoneNumber,
				recipientFirstName: firstName,
				recipientLastName: lastName,
				redeliveryString: price,
				items: items
			}

			try {
				const response = await api.post("/nova/orders", orderData)
				const data = response.data
				setOrderError('')
				setLoadingOrder(false)
				const ttn = data.ttn
				setTTN(ttn)
			} catch (error) {
				console.log("ERROR", error)
				setLoadingOrder(false)
				setOrderError("API")
				// navigate('/')
			}
		}

		createOrder()
    }

    return (
			<>
				<>
					{TTN ? (
						<>
							<h1>
								Дякуємо за оформлення замовлення! Знизу можна побачити та
								скопіювати експрес-накладну
							</h1>
							<h1>{TTN}</h1>
						</>
					) : (
						<>
							<h1>Замовлення</h1>
							<form className='order' onSubmit={handleSubmit}>
								<OrderForm />
								<OrderItem />
							</form>
						</>
					)}
				</>
			</>
		)
}


export default Order
