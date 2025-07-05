import { useContext, useEffect } from 'react'

import ClearButton from '../ClearButton/ClearButton'

import { OrderContext } from '../../../context/OrderContext'

import { validateName, validatePhoneNumber } from '../../../utils/validation'

import './OrderContact.css'


function OrderContact() {
	const {
		phoneNumber,
		setPhoneNumber,
		firstName,
		setFirstName,
		lastName,
		setLastName,
		firstNameError,
		setFirstNameError,
		lastNameError,
		setLastNameError,
		phoneNumberError,
		setPhoneNumberError,
	} = useContext(OrderContext)

	const changePhoneNumber = event => {
		setPhoneNumber(() => event.target.value)
	}
	const changeFirstName = event => {
		setFirstName(() => event.target.value)
	}
	const changeLastName = event => {
		setLastName(() => event.target.value)
	}

	useEffect(() => {
		const message = validatePhoneNumber(phoneNumber)
		setPhoneNumberError(message)
	}, [phoneNumber])

	useEffect(() => {
		const message = validateName(firstName, "ім'я")
		setFirstNameError(message)
	}, [firstName])

	useEffect(() => {
		const message = validateName(lastName, "прізвище")
		setLastNameError(message)
	}, [lastName])

	function clear() {
		setPhoneNumber('')
		setFirstName('')
		setLastName('')
	}

	return (
		<div className='order-form-item'>
			<h2>Контактні дані</h2>
			<div>
				<div className='order-input'>
					<label htmlFor='phone-number'>Номер телефону</label>
					<input
						id='phone-number'
						onChange={changePhoneNumber}
						value={phoneNumber}
						placeholder='Введіть ваш номер телефону'
						className='order-input-field'
					/>
					<p className='error-field'>{phoneNumberError}</p>
				</div>
				<div className='order-input'>
					<label htmlFor='first-name'>Ім'я</label>
					<input
						id='first-name'
						onChange={changeFirstName}
						value={firstName}
						placeholder="Введіть ваше ім'я"
						className='order-input-field'
					/>
					<p className='error-field'>{firstNameError}</p>
				</div>
				<div className='order-input'>
					<label htmlFor='last-name'>Прізвище</label>
					<input
						id='last-name'
						onChange={changeLastName}
						value={lastName}
						placeholder="Введіть ваше прізвище"
						className='order-input-field'
					/>
					<p className='error-field'>{lastNameError}</p>
				</div>
			</div>
			<ClearButton clearFunction={clear} label='Очистити контактні дані' />
		</div>
	)
}

export default OrderContact
