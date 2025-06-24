import { useContext } from 'react'

import NovaShipping from '../NovaShipping/NovaShipping'
// import MeestShipping from '../MeestShipping/MeestShipping'
// import UkrShipping from '../UkrShipping/UkrShipping'
import Shipping from '../Shipping/Shipping'
import ClearButton from '../ClearButton/ClearButton'

import { OrderContext } from '../../../context/OrderContext'

import './OrderShipping.css'


function OrderShipping() {

    const {
			setSelectedShipping
		} = useContext(OrderContext)

	function clear() {
		setSelectedShipping(null)
	}

	function filter(data, value) {
		const cleanData = data.filter(element =>
			element.title.toLowerCase().startsWith(value.toLowerCase())
		)
		return cleanData
	}

	return (
		<div className='order-form-item'>
			<h2>Shipping</h2>
			<div className='order-shipping'>
				<Shipping
					id='nova'
					label='Nova Post'
					shippingElement=<NovaShipping filterFunction={filter} />
				/>
				{/* <Shipping
					id='ukr'
					label='Ukr Post'
					shippingElement=<UkrShipping filterFunction={filter} />
				/>
				<Shipping
					id='meest'
					label='Meest Ukraine Post'
					shippingElement=<MeestShipping filterFunction={filter} />
				/> */}
			</div>
			<ClearButton clearFunction={clear} label='Clear shipping options' />
		</div>
	)
}


export default OrderShipping
