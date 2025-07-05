import { createContext, useState } from 'react'


const OrderContext = createContext()


const OrderContextProvider = ({ children }) => {

	const [ image, setImage ] = useState(null)
    const [ title, setTitle ] = useState('')
    const [ price, setPrice ] = useState('')
	const [ currency, setCurrency ] = useState('')
	const [ weight, setWeight ] = useState(null)
	const [ description, setDescription ] = useState(null)
	const [ items, setItems ] = useState(null)

    const [ phoneNumber, setPhoneNumber ] = useState('')
    const [ firstName, setFirstName ] = useState('')
    const [ lastName, setLastName ] = useState('')
    const [ firstNameError, setFirstNameError ] = useState("Ім'я не може бути порожнім")
    const [ lastNameError, setLastNameError ] = useState('Недійсне прізвище')
    const [ phoneNumberError, setPhoneNumberError ] = useState("Недійсний номер телефону")

	const [ selectedShipping, setSelectedShipping ] = useState(null)
    const [ selectedLocality, setSelectedLocality ] = useState(null)
	const [ selectedPoint, setSelectedPoint ] = useState(null)
	const [ localityError, setLocalityError ] = useState("Населений пункт для доставки не обраний")
	const [ pointError, setPointError ] = useState("Адреса доставки не обрана")

	const [ loadingOrder, setLoadingOrder ] = useState(false)
	const [ orderError, setOrderError ] = useState("")

	const [ TTN, setTTN ] = useState(null)

	return (
		<OrderContext.Provider
			value={{
				image,
				title,
				price,
				currency,
				setImage,
				setPrice,
				setTitle,
				setCurrency,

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

				selectedShipping,
				setSelectedShipping,
				selectedLocality,
				setSelectedLocality,
				selectedPoint,
				setSelectedPoint,

				localityError,
				setLocalityError,
				pointError,
				setPointError,

				weight,
				setWeight,
				description,
				setDescription,
				items,
				setItems,

				loadingOrder,
				setLoadingOrder,

				orderError,
				setOrderError,

				TTN,
				setTTN
			}}
		>
			{children}
		</OrderContext.Provider>
	)
}


export { OrderContext, OrderContextProvider }
