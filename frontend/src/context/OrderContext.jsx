import { createContext, useState } from 'react'
<<<<<<< HEAD
=======

>>>>>>> aaaa3ac (Mister business Branch (#5))

const OrderContext = createContext()

<<<<<<< HEAD
export const OrderContextProvider = ({ children }) => {
    const [ image, setImage ] = useState(null)
    const [ title, setTitle ] = useState('Title')
    const [ price, setPrice ] = useState('Price')
    const [ phoneNumber, setPhoneNumber ] = useState('')
    const [ firstName, setFirstName ] = useState('')
    const [ lastName, setLastName ] = useState('')
    const [ firstNameError, setFirstNameError ] = useState("Invalid first name")
    const [ lastNameError, setLastNameError ] = useState("Invalid last name")
    const [ phoneNumberError, setPhoneNumberError ] = useState("Invalid phone number")
    const [ selectedShipping, setSelectedShipping ] = useState(null)

<<<<<<< HEAD
    useEffect(() => {
        const fetchItemData = async() => {

        }
    }, [])
=======
    const changeShippingConditions = function(event) {
        setSelectedShippingConditions(event.target.value)
    }
>>>>>>> 218f0b2 (base-order-form-structure_shipping_development)
=======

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
>>>>>>> aaaa3ac (Mister business Branch (#5))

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
<<<<<<< HEAD
<<<<<<< HEAD
                setFirstNameError,
                lastNameError,
                setLastNameError,
                phoneNumberError,
                setPhoneNumberError,
                selectedShipping,
                setSelectedShipping
=======
=======
>>>>>>> aaaa3ac (Mister business Branch (#5))
				setFirstNameError,
				lastNameError,
				setLastNameError,
				phoneNumberError,
				setPhoneNumberError,

				selectedShipping,
				setSelectedShipping,
<<<<<<< HEAD
				selectedShippingConditions,
				changeShippingConditions,
				setSelectedShippingConditions,
				setSelectedPayment,
				selectedPayment,
				setImage,
				setPrice,
				setTitle
>>>>>>> 218f0b2 (base-order-form-structure_shipping_development)
=======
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
>>>>>>> aaaa3ac (Mister business Branch (#5))
			}}
		>
			{children}
		</OrderContext.Provider>
	)
}


export { OrderContext, OrderContextProvider }
