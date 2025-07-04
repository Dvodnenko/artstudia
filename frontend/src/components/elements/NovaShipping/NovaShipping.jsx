import { useContext, useEffect, useState } from 'react'
import { useNavigate } from 'react-router-dom'

import SearchSystem from '../SearchSystem/SearchSystem'

import { OrderContext } from '../../../context/OrderContext'

import api from '../../../api'

import './NovaShipping.css'


function NovaShipping() {
	const navigate = useNavigate()

	const [ localities, setLocalities ] = useState([])
	const [ points, setPoints ] = useState([])

    const {
		selectedLocality,
		setSelectedLocality,
		setSelectedPoint,
		selectedPoint
	} = useContext(OrderContext)

	function filterLocality(data, value, addValue = null) {
		const cleanData = data.filter(element =>
			element.title.toLowerCase().startsWith(value.toLowerCase())
		)
		return cleanData
	}

	function filterPoint(data, value, cityRef) {
		const cleanData = data.filter(element =>
			element.cityRef === cityRef && element.title.toLowerCase().includes(value.toLowerCase())
		)
		return cleanData
	}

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
					searchItemWarning={`Не вибраний населений пункт`}
					searchItemPlaceholder={`Оберіть населений пункт`}
					searchItemId={`nova-locality`}
					// label={`jojo`}
					data={localities}
					value={selectedLocality}
					setValue={setSelectedLocality}
					valueName={`fullTitle`}
					filterFunction={filterLocality}
				/>
				{selectedLocality ? (
					<SearchSystem
						searchItemWarning={`Не вибрана адреса доставки`}
						searchItemPlaceholder={`Оберіть адресу доставки`}
						searchItemId={`nova-point`}
						// label={`jojo`}
						data={points}
						value={selectedPoint}
						setValue={setSelectedPoint}
						valueName={`title`}
						filterFunction={filterPoint}
						addValue={selectedLocality ? selectedLocality.cityRef : null}
					/>
				) : null}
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
