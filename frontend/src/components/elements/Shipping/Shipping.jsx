import { useContext } from "react"

import { OrderContext } from "../../../context/OrderContext"

import './Shipping.css'


function Shipping({ id, label, shippingElement }) {
    
    const {
            selectedShipping,
            setSelectedShipping,
			setSelectedLocality,
			setSelectedPoint
        } = useContext(OrderContext)

    function changeShipping(event) {
        setSelectedShipping(event.target.value)
		setSelectedLocality(null)
		setSelectedPoint(null)
    }

    return (
			<div className={`order-radio`}>
				<label htmlFor={id}>{label}</label>
				<input
					type='radio'
					id={id}
					name='shipping'
					value={id}
					checked={selectedShipping === id}
					onChange={changeShipping}
				/>
				{selectedShipping === id && shippingElement}
			</div>
		)

}


export default Shipping
