import data from "../../generated/filings.json";
import FilingTracker from "../../components/FilingTracker";
export default function Page(){return <FilingTracker data={data}/>}
