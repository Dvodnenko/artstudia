import { useContext, useEffect, useState } from 'react'
import { useNavigate } from 'react-router-dom'

import SearchSystem from '../SearchSystem/SearchSystem'

import { OrderContext } from '../../../context/OrderContext'

import api from '../../../api'

import './NovaShipping.css'


function NovaShipping({ filterFunction }) {
	const navigate = useNavigate()

	const [ localities, setLocalities ] = useState([])
	const [ points, setPoints ] = useState([])

    const {
		selectedLocality,
		setSelectedLocality,
		setSelectedPoint,
		selectedPoint
	} = useContext(OrderContext)

	useEffect(() => {
		const fetchData = async () => {
			try {
				let responseLocalities = await api.get('/nova/localities/')
				let responsePoints = await api.get('/nova/points/')
				setLocalities(responseLocalities.data.data)
				setPoints(responsePoints.data.data)

			} catch (error) {
				navigate('/')
			}
		}

		fetchData()
	}, [])

    return (
			<>
				<SearchSystem
					searchItemName={`locality`}
					searchItemId={`nova-locality`}
					// label={`jojo`}
					data={localities}
					value={selectedLocality}
					setValue={setSelectedLocality}
					valueName={`fullTitle`}
					filterFunction={filterFunction}
				/>
				{ selectedLocality ?  
				<SearchSystem
					searchItemName={`delivery point`}
					searchItemId={`nova-point`}
					// label={`jojo`}
					data={points}
					value={selectedPoint}
					setValue={setSelectedPoint}
					valueName={`title`}
					filterFunction={filterFunction}
				/> : null}
			</>
		)
}


export default NovaShipping


{
	/* <div className='shipping-radio'>
	<label for='nova-parcel-locker'>Parcel locker</label>
	<input
		type='radio'
		id='nova-parcel-locker'
		name='nova-shipping-conditions'
		value='nova-parcel-locker'
		checked={selectedShippingConditions === 'nova-parcel-locker'}
		onChange={changeShippingConditions}
	/>
</div> */
}
