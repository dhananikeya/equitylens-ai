import data from "../../../intelligence/src/company-data.json";
import Research from "../../components/Research";
import type {Dataset} from "../../components/types";
export default function Page(){return <Research data={data as unknown as Dataset}/>}
