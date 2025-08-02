import { useEffect, useContext, useState } from 'react'

import SearchArea from '../SearchArea/SearchArea'

import './SearchSystem.css'


function SearchSystem({
	searchItemWarning,
	searchItemPlaceholder,
	searchItemId,
	// label,
	data,
	value,
	setValue,
	valueName,
	filterFunction,
	addValue = null
}) {

	const [ searchValue, setSearchValue ] = useState("")
	const [ searchElements, setSearchElements ] = useState([])

	const changeSearchValue = event => {
		setSearchValue(event.target.value)
	}

	useEffect(() => {
		if (!searchValue) {
			return
		}
		setSearchElements(filterFunction(data, searchValue, addValue))
	}, [searchValue])

	return (
		<div className='search'>
			<div className='search-selected-item'>
				{value ? value[valueName] :  searchItemWarning }
			</div>
			{/* <label htmlFor={`search-value-${searchItemId}r`}>{label}</label> */}
			<div className={value ? 'hide' : ''}>
				<input
					type='text'
					id={`search-value-${searchItemId}`}
					placeholder={searchItemPlaceholder}
					value={searchValue}
					onChange={changeSearchValue}
				/>
				<SearchArea
					data={searchValue ? searchElements : []}
					valueName={valueName}
					setValue={setValue}
				/>
			</div>
		</div>
	)
}


export default SearchSystem
