package io.libdmmy.huk;

import android.app.*;
import android.os.*;
import android.widget.*;

public class MainActivity extends Activity {
	@Override
	public void onCreate(Bundle bundle) {
		super.onCreate(bundle);
		Toast t = Toast.makeText(this, "hi", Toast.LENGTH_LONG);

		t.show();
	}
}