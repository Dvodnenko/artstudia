import { createContext, useState } from 'react'


const OrderContext = createContext()


const OrderContextProvider = ({ children }) => {

	const [ image, setImage ] = useState(null)
    const [ title, setTitle ] = useState('Title')
    const [ price, setPrice ] = useState('Price')
	const [ currency, setCurrency ] = useState('')

    const [ phoneNumber, setPhoneNumber ] = useState('')
    const [ firstName, setFirstName ] = useState('')
    const [ lastName, setLastName ] = useState('')
    const [ firstNameError, setFirstNameError ] = useState("Invalid first name")
    const [ lastNameError, setLastNameError ] = useState("Invalid last name")
    const [ phoneNumberError, setPhoneNumberError ] = useState("Invalid phone number")

	const [ selectedShipping, setSelectedShipping ] = useState(null)
    const [ selectedLocality, setSelectedLocality ] = useState(null)
	const [ selectedPoint, setSelectedPoint ] = useState(null)
	const [ localityError, setLocalityError ] = useState("No locality selected")
	const [ pointError, setPointError ] = useState("No delivery point selected")

	const [ weight, setWeight ] = useState(null)
	const [ description, setDescription ] = useState(null)
	const [ items, setItems ] = useState([])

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
				setItems
			}}
		>
			{children}
		</OrderContext.Provider>
	)
}


export { OrderContext, OrderContextProvider }
