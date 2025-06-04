import { createContext, useState } from 'react'

export const OrderContext = createContext()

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

	return (
		<OrderContext.Provider
			value={{
				image,
				title,
				price,
				phoneNumber,
				setPhoneNumber,
				firstName,
				setFirstName,
				lastName,
				setLastName,
				firstNameError,
<<<<<<< HEAD
                setFirstNameError,
                lastNameError,
                setLastNameError,
                phoneNumberError,
                setPhoneNumberError,
                selectedShipping,
                setSelectedShipping
=======
				setFirstNameError,
				lastNameError,
				setLastNameError,
				phoneNumberError,
				setPhoneNumberError,
				selectedShipping,
				setSelectedShipping,
				selectedShippingConditions,
				changeShippingConditions,
				setSelectedShippingConditions,
				setSelectedPayment,
				selectedPayment,
				setImage,
				setPrice,
				setTitle
>>>>>>> 218f0b2 (base-order-form-structure_shipping_development)
			}}
		>
			{children}
		</OrderContext.Provider>
	)
}
